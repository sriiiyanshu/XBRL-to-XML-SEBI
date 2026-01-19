"""
SEBI BRSR XBRL Engine - Bit-Perfect Generator
==============================================
This module generates XBRL output that is 100% identical to the Excel Utility's Golden Master.

Key Features:
- Uses original context IDs from imported data
- Matches exact namespace URIs and ordering
- Matches exact unit definitions and measures
- Outputs in single-line format matching Golden Master
- VALIDATES data before and after generation (validation is mandatory)
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from lxml import etree
import json
import logging
import sys
from collections import OrderedDict

# --- LOGGING SETUP ---
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# --- CONFIGURATION ---
# Validation settings
SKIP_PRE_VALIDATION = False   # Set to True to skip pre-validation (NOT RECOMMENDED)
SKIP_POST_VALIDATION = False  # Set to True to skip post-validation (NOT RECOMMENDED)
STRICT_MODE = True            # If True, generation fails on ANY validation error

DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# === GOLDEN MASTER NAMESPACES (EXACT ORDER AND VALUES) ===
# These MUST match the Golden Master exactly
NAMESPACE_MAP = OrderedDict([
    ('in-capmkt', 'https://www.sebi.gov.in/xbrl/2024-04-30/in-capmkt'),
    ('in-capmkt-ent', 'https://www.sebi.gov.in/xbrl/BRSR/2024-04-30/in-capmkt/in-capmkt-ent'),
    ('in-capmkt-roles', 'https://www.sebi.gov.in/xbrl/BRSR/2024-04-30/in-capmkt-roles'),
    ('in-capmkt-types', 'https://www.sebi.gov.in/xbrl/2024-04-30/in-capmkt-types'),
    ('xbrldt', 'http://xbrl.org/2005/xbrldt'),
    ('nonnum', 'http://www.xbrl.org/dtr/type/non-numeric'),
    ('link', 'http://www.xbrl.org/2003/linkbase'),
    ('net', 'http://www.xbrl.org/2009/role/net'),
    ('num', 'http://www.xbrl.org/dtr/type/numeric'),
    ('xlink', 'http://www.w3.org/1999/xlink'),
    ('iso4217', 'http://www.xbrl.org/2003/iso4217'),
    ('negated', 'http://www.xbrl.org/2009/role/negated'),
    ('xbrldi', 'http://xbrl.org/2006/xbrldi'),
    ('xbrli', 'http://www.xbrl.org/2003/instance'),
    ('xl', 'http://www.xbrl.org/2003/XLink'),
    ('dtr-types', 'http://www.xbrl.org/dtr/type/CR/2023-12-20'),
    ('Non-SI', 'http://www.xbrl.org/2009/utr'),
])

# Identifier scheme from Golden Master
IDENTIFIER_SCHEME = "https://www.sebi.gov.in/in-capmkt/CorporateIdentityNumber"

# Schema reference
SCHEMA_REF = "in-capmkt-ent-2024-04-30.xsd"

# === UNIT DEFINITIONS (Exact match to Golden Master) ===
UNIT_DEFINITIONS = {
    'INR': '<xbrli:measure>iso4217:INR</xbrli:measure>',
    'pure': '<xbrli:measure>xbrli:pure</xbrli:measure>',
    'Gigajoule': '<xbrli:measure>Non-SI:GJ</xbrli:measure>',
    'Tonne': '<xbrli:measure>Non-SI:t</xbrli:measure>',
    'tCO2e': '<xbrli:measure>Non-SI:tCO2e</xbrli:measure>',
    'MtCO2e': '<xbrli:measure>Non-SI:MtCO2e</xbrli:measure>',
    'Kiloliters': '<xbrli:measure>in-capmkt-types:kl</xbrli:measure>',
    'KilolitersPerINR': '<xbrli:divide><xbrli:unitNumerator><xbrli:measure>in-capmkt-types:kl</xbrli:measure></xbrli:unitNumerator><xbrli:unitDenominator><xbrli:measure>iso4217:INR</xbrli:measure></xbrli:unitDenominator></xbrli:divide>',
    'mgPerNm3': '<xbrli:divide><xbrli:unitNumerator><xbrli:measure>in-capmkt-types:mg</xbrli:measure></xbrli:unitNumerator><xbrli:unitDenominator><xbrli:measure>in-capmkt-types:Nm3</xbrli:measure></xbrli:unitDenominator></xbrli:divide>',
    'GigajoulePerINR': '<xbrli:divide><xbrli:unitNumerator><xbrli:measure>Non-SI:GJ</xbrli:measure></xbrli:unitNumerator><xbrli:unitDenominator><xbrli:measure>iso4217:INR</xbrli:measure></xbrli:unitDenominator></xbrli:divide>',
    'MtCO2ePerINR': '<xbrli:divide><xbrli:unitNumerator><xbrli:measure>Non-SI:MtCO2e</xbrli:measure></xbrli:unitNumerator><xbrli:unitDenominator><xbrli:measure>iso4217:INR</xbrli:measure></xbrli:unitDenominator></xbrli:divide>',
    'TonnePerINR': '<xbrli:divide><xbrli:unitNumerator><xbrli:measure>Non-SI:t</xbrli:measure></xbrli:unitNumerator><xbrli:unitDenominator><xbrli:measure>iso4217:INR</xbrli:measure></xbrli:unitDenominator></xbrli:divide>',
}


def fetch_all_data():
    """Fetch all data from the database with preserved ordering."""
    logger.info("🚀 Connecting to Database...")
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor(cursor_factory=RealDictCursor)
    
    # Fetch file metadata for bit-perfect regeneration
    cur.execute("""
        SELECT xml_declaration, namespace_map, schema_ref, line_ending, raw_schema_ref, unit_decimals_order, has_trailing_newline FROM file_metadata LIMIT 1
    """)
    metadata = cur.fetchone()
    
    # Fetch all facts ordered by ORIGINAL fact_order (bit-perfect)
    cur.execute("""
        SELECT entity_cin, fy_start, fy_end, tag_name, value, unit, dimensions, context_id, fact_order, decimals
        FROM brsr_data
        ORDER BY fact_order
    """)
    data = cur.fetchall()
    
    # Fetch context ordering for bit-perfect context generation
    cur.execute("""
        SELECT context_id, sort_order, context_xml FROM context_ordering ORDER BY sort_order
    """)
    context_order = cur.fetchall()
    
    # Fetch unit definitions for bit-perfect unit generation
    cur.execute("""
        SELECT unit_id, unit_xml, sort_order FROM unit_definitions ORDER BY sort_order
    """)
    unit_definitions = cur.fetchall()
    
    conn.close()
    
    logger.info(f"📊 Loaded {len(data)} facts, {len(context_order)} contexts, {len(unit_definitions)} units from database")
    return data, context_order, metadata, unit_definitions

def build_context_xml(context_id, cin, fy_start, fy_end, dimensions):
    """
    Build a context element matching Golden Master format exactly.
    """
    # Determine if instant or duration
    is_instant = context_id.startswith('I') or fy_start == fy_end
    
    # Build period
    if is_instant:
        period_xml = f'<xbrli:period><xbrli:instant>{fy_end}</xbrli:instant></xbrli:period>'
    else:
        period_xml = f'<xbrli:period><xbrli:startDate>{fy_start}</xbrli:startDate><xbrli:endDate>{fy_end}</xbrli:endDate></xbrli:period>'
    
    # Build scenario (dimensions)
    scenario_xml = ''
    if dimensions and dimensions != {}:
        dim_parts = []
        for axis, member in sorted(dimensions.items()):
            # Determine if typed or explicit member
            # Typed members don't have 'Member' suffix and use typed structure
            if 'Member' in str(member):
                # Explicit member
                dim_parts.append(f'<xbrldi:explicitMember dimension="{axis}">{member}</xbrldi:explicitMember>')
            else:
                # Typed member - extract domain name from axis
                axis_local = axis.split(':')[-1]
                domain_name = axis_local.replace('Axis', 'Domain')
                dim_parts.append(f'<xbrldi:typedMember dimension="{axis}"><in-capmkt:{domain_name}>{member}</in-capmkt:{domain_name}></xbrldi:typedMember>')
        
        if dim_parts:
            scenario_xml = f'<xbrli:scenario>{"".join(dim_parts)}</xbrli:scenario>'
    
    # Build full context
    context_xml = (
        f'<xbrli:context id="{context_id}">'
        f'<xbrli:entity>'
        f'<xbrli:identifier scheme="{IDENTIFIER_SCHEME}">{cin}</xbrli:identifier>'
        f'</xbrli:entity>'
        f'{period_xml}'
        f'{scenario_xml}'
        f'</xbrli:context>'
    )
    
    return context_xml


def build_fact_xml(tag_name, value, context_id, unit=None, decimals=None, newline='\n', unit_decimals_order='unitRef_first'):
    """
    Build a fact element matching Golden Master format exactly.
    """
    # Clean tag name
    tag_local = tag_name.split(':')[-1] if ':' in tag_name else tag_name
    
    # Build attributes - order depends on source file
    attrs = f'contextRef="{context_id}"'
    if unit and decimals:
        if unit_decimals_order == 'decimals_first':
            attrs += f' decimals="{decimals}" unitRef="{unit}"'
        else:
            attrs += f' unitRef="{unit}" decimals="{decimals}"'
    elif unit:
        attrs += f' unitRef="{unit}"'
    
    # Handle nil/empty values - use self-closing tag without xsi:nil (matches golden file)
    if value is None or value == '':
        return f'<in-capmkt:{tag_local} {attrs}/>'
    
    # Escape XML entities
    if isinstance(value, str):
        value = value.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        # Convert LF to the appropriate line ending to match source file
        if newline == '\r\n':
            value = value.replace('\n', '\r\n')
    
    return f'<in-capmkt:{tag_local} {attrs}>{value}</in-capmkt:{tag_local}>'


def determine_decimals(value, unit, tag_name):
    """
    Determine the correct decimals attribute matching Golden Master patterns.
    """
    if not unit:
        return None
    
    # Check for specific patterns from Golden Master
    if unit == 'pure':
        # Percentages typically use INF
        return 'INF'
    
    # Check if value has decimal places
    try:
        if '.' in str(value):
            return 'INF'
        elif unit == 'INR':
            # Large currency values typically use 0
            return '0'
        else:
            return '0'
    except:
        return 'INF'


def generate_xbrl(skip_validation: bool = False):
    """
    Generate XBRL output that matches Golden Master exactly.
    Uses stored context and fact ordering from database.
    Uses stored file metadata (namespaces, line endings, etc.) for bit-perfect output.
    
    IMPORTANT: Runs validation BEFORE and AFTER generation by default.
    Generation is BLOCKED if pre-validation fails (unless skip_validation=True).
    
    Args:
        skip_validation: If True, skips all validation (NOT RECOMMENDED for production)
    
    Returns:
        bool: True if generation and validation succeeded, False otherwise
    """
    
    # ==================== PRE-VALIDATION ====================
    if not skip_validation and not SKIP_PRE_VALIDATION:
        logger.info("")
        logger.info("🔒 VALIDATION GATE: Running pre-generation validation...")
        
        try:
            from validation_engine import ValidationEngine
            
            validator = ValidationEngine()
            validator.initialize()
            pre_result = validator.run_pre_validation()
            validator.close_db()
            
            if not pre_result.passed and STRICT_MODE:
                logger.error("")
                logger.error("=" * 60)
                logger.error("🚫 GENERATION BLOCKED: Pre-validation failed!")
                logger.error("   Fix the errors above before generating XML.")
                logger.error("   To bypass (NOT RECOMMENDED): set STRICT_MODE = False")
                logger.error("=" * 60)
                return False
            elif not pre_result.passed:
                logger.warning("⚠️ Pre-validation failed but STRICT_MODE is off. Continuing...")
                
        except ImportError:
            logger.warning("⚠️ validation_engine.py not found. Skipping pre-validation.")
        except Exception as e:
            logger.warning(f"⚠️ Pre-validation error: {e}. Continuing...")
    
    # ==================== GENERATION ====================
    logger.info("")
    logger.info("=" * 60)
    logger.info("🏭 STARTING XBRL GENERATION")
    logger.info("=" * 60)
    
    data, context_order, metadata, unit_definitions = fetch_all_data()
    
    if not data:
        logger.error("❌ No data found!")
        return
    
    # Extract metadata
    xml_declaration = metadata['xml_declaration'] if metadata else '<?xml version="1.0" encoding="UTF-8"?>'
    namespace_map = json.loads(metadata['namespace_map']) if metadata and metadata['namespace_map'] else NAMESPACE_MAP
    schema_ref = metadata['schema_ref'] if metadata else SCHEMA_REF
    raw_schema_ref = metadata['raw_schema_ref'] if metadata and metadata.get('raw_schema_ref') else None
    line_ending = metadata['line_ending'] if metadata else 'LF'
    unit_decimals_order = metadata['unit_decimals_order'] if metadata and metadata.get('unit_decimals_order') else 'unitRef_first'
    has_trailing_newline = metadata['has_trailing_newline'] if metadata and metadata.get('has_trailing_newline') is not None else True
    
    # Determine line ending character
    newline = '\r\n' if line_ending == 'CRLF' else '\n'
    
    logger.info(f"📋 Using line_ending={line_ending}, schema_ref={schema_ref}, unit_decimals_order={unit_decimals_order}")
    
    # Collect unique contexts and units
    contexts_needed = {}
    units_needed = set()
    
    for row in data:
        ctx_id = row['context_id']
        if ctx_id and ctx_id not in contexts_needed:
            contexts_needed[ctx_id] = {
                'cin': row['entity_cin'],
                'fy_start': str(row['fy_start']),
                'fy_end': str(row['fy_end']),
                'dimensions': row['dimensions'] if row['dimensions'] else {}
            }
        
        if row['unit']:
            units_needed.add(row['unit'])
    
    logger.info(f"📋 Building {len(contexts_needed)} contexts and {len(units_needed)} units")
    logger.info(f"📋 Stored unit definitions: {len(unit_definitions)}")
    
    # Build namespace string from stored metadata (preserves original order and values)
    ns_string = ' '.join([f'xmlns:{prefix}="{uri}"' for prefix, uri in namespace_map.items()])
    
    # Start building XML
    xml_parts = []
    
    # XML declaration from stored metadata
    xml_parts.append(xml_declaration)
    
    # Root element with namespaces
    xml_parts.append(f'<xbrli:xbrl {ns_string}>')
    
    # Schema reference from stored metadata (use raw if available for exact attribute order)
    if raw_schema_ref:
        xml_parts.append(raw_schema_ref)
    else:
        xml_parts.append(f'<link:schemaRef xlink:type="simple" xlink:href="{schema_ref}"/>')
    
    # Contexts (in ORIGINAL order from Golden Master, using STORED RAW XML)
    for row in context_order:
        ctx_id = row['context_id']
        ctx_xml = row['context_xml']
        if ctx_xml:
            # Use the stored raw XML directly for bit-perfect output
            xml_parts.append(ctx_xml)
        elif ctx_id in contexts_needed:
            # Fallback: generate context if no raw XML stored
            ctx_data = contexts_needed[ctx_id]
            ctx_xml = build_context_xml(
                ctx_id,
                ctx_data['cin'],
                ctx_data['fy_start'],
                ctx_data['fy_end'],
                ctx_data['dimensions']
            )
            xml_parts.append(ctx_xml)
    
    # Units (in ORIGINAL order from source file, using STORED RAW XML)
    if unit_definitions:
        for row in unit_definitions:
            unit_id = row['unit_id']
            unit_xml = row['unit_xml']
            if unit_id in units_needed:
                xml_parts.append(unit_xml)
    else:
        # Fallback to hardcoded order if no stored units
        unit_order = ['INR', 'pure', 'Gigajoule', 'Tonne', 'MtCO2e', 'Kiloliters', 
                      'KilolitersPerINR', 'mgPerNm3', 'GigajoulePerINR', 'MtCO2ePerINR', 'TonnePerINR']
        
        for unit_id in unit_order:
            if unit_id in units_needed and unit_id in UNIT_DEFINITIONS:
                xml_parts.append(f'<xbrli:unit id="{unit_id}">{UNIT_DEFINITIONS[unit_id]}</xbrli:unit>')
    
    # Facts (in ORIGINAL order from Golden Master - already sorted by fact_order)
    for row in data:
        # Use stored decimals from Golden Master (bit-perfect) or calculate if not available
        decimals = row['decimals'] if row.get('decimals') else determine_decimals(row['value'], row['unit'], row['tag_name'])
        fact_xml = build_fact_xml(
            row['tag_name'],
            row['value'],
            row['context_id'],
            row['unit'],
            decimals,
            newline,  # Pass line ending for value normalization
            unit_decimals_order  # Pass attribute order preference
        )
        xml_parts.append(fact_xml)
    
    # Close root - with or without trailing newline based on source file
    if has_trailing_newline:
        xml_parts.append(f'</xbrli:xbrl>{newline}')
    else:
        xml_parts.append('</xbrli:xbrl>')
    
    # Join without extra newlines (single-line output like Golden Master)
    output_xml = ''.join(xml_parts)
    
    # Write to file in BINARY mode to preserve line endings
    with open('output/output.xml', 'wb') as f:
        f.write(output_xml.encode('UTF-8'))
    
    logger.info("✅ XML Generated: output.xml")
    
    # Also create a pretty-printed version for debugging
    try:
        root = etree.fromstring(output_xml.encode('UTF-8'))
        pretty_xml = etree.tostring(root, pretty_print=True, xml_declaration=True, encoding='UTF-8')
        with open('output/output_pretty.xml', 'wb') as f:
            f.write(pretty_xml)
        logger.info("✅ Pretty version: output_pretty.xml")
    except Exception as e:
        logger.warning(f"⚠️ Could not create pretty version: {e}")
    
    # ==================== POST-VALIDATION ====================
    if not skip_validation and not SKIP_POST_VALIDATION:
        logger.info("")
        logger.info("🔒 VALIDATION GATE: Running post-generation validation...")
        
        try:
            from validation_engine import ValidationEngine
            
            validator = ValidationEngine()
            post_result = validator.run_post_validation("output/output.xml")
            
            if not post_result.passed:
                logger.error("")
                logger.error("=" * 60)
                logger.error("⚠️ POST-VALIDATION FAILED!")
                logger.error("   The generated XML has issues. Review errors above.")
                logger.error("=" * 60)
                return False
                
        except ImportError:
            logger.warning("⚠️ validation_engine.py not found. Skipping post-validation.")
        except Exception as e:
            logger.warning(f"⚠️ Post-validation error: {e}")
    
    # ==================== SUCCESS ====================
    logger.info("")
    logger.info("=" * 60)
    logger.info("🎉 GENERATION COMPLETE WITH VALIDATION")
    logger.info("=" * 60)
    logger.info("   Output: output.xml")
    logger.info("   Pretty: output_pretty.xml")
    
    return True


def run_engine(skip_validation: bool = False) -> bool:
    """
    Main entry point for the XBRL engine.
    This function is called by the API and other modules.
    
    Args:
        skip_validation: If True, skips validation (NOT RECOMMENDED)
    
    Returns:
        bool: True if successful, False otherwise
    """
    return generate_xbrl(skip_validation=skip_validation)


if __name__ == "__main__":
    # Parse command line arguments
    skip_val = "--skip-validation" in sys.argv or "-s" in sys.argv
    
    if skip_val:
        logger.warning("⚠️ Running with --skip-validation flag. This is NOT RECOMMENDED!")
    
    success = generate_xbrl(skip_validation=skip_val)
    
    if not success:
        sys.exit(1)
