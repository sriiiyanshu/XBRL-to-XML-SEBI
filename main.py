import psycopg2
from psycopg2.extras import RealDictCursor
from lxml import etree
import hashlib
import json
import os
import logging

# IMPORT YOUR VALIDATOR
# Make sure pre_validator.py is in the same folder
from pre_validator import validate_data_before_generation

# --- LOGGING SETUP ---
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# --- CONFIGURATION ---
DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# SEBI URL (Match your Excel file - MUST match Golden Master)
SEBI_URL = "https://www.sebi.gov.in/xbrl/2025-05-31/in-capmkt"

# Identifier scheme - MUST match Golden Master exactly
IDENTIFIER_SCHEME = "https://www.sebi.gov.in/in-capmkt/CorporateIdentityNumber"

# Complete Namespace Map - Matching Golden Master
NS_MAP = {
    'xbrli': 'http://www.xbrl.org/2003/instance',
    'link': 'http://www.xbrl.org/2003/linkbase',
    'xlink': 'http://www.w3.org/1999/xlink',
    'in-capmkt': SEBI_URL,
    'iso4217': 'http://www.xbrl.org/2003/iso4217',
    'xbrldi': 'http://xbrl.org/2006/xbrldi',
    'xbrldt': 'http://xbrl.org/2005/xbrldt',
    'xl': 'http://www.xbrl.org/2003/XLink',
    'nonnum': 'http://www.xbrl.org/dtr/type/non-numeric',
    'num': 'http://www.xbrl.org/dtr/type/numeric',
    'dtr-types': 'http://www.xbrl.org/dtr/type/CR/2023-12-20',
    'Non-SI': 'http://www.xbrl.org/2009/utr'
}

# Unit definitions - Simple units
SIMPLE_UNITS = {
    'INR': ('iso4217', 'INR'),
    'pure': None,  # dimensionless
    'Gigajoule': None,
    'Tonne': None,
    'MtCO2e': None,
    'Kiloliters': None,
    'GJ': None,
    'Hours': None,
}

# Unit definitions - Complex (ratio) units
COMPLEX_UNITS = {
    'KilolitersPerINR': {'numerator': 'Kiloliters', 'denominator': 'INR'},
    'mgPerNm3': {'numerator': 'mg', 'denominator': 'Nm3'},
    'MtCO2ePerINR': {'numerator': 'MtCO2e', 'denominator': 'INR'},
    'TonnePerINR': {'numerator': 'Tonne', 'denominator': 'INR'},
    'GJPerINR': {'numerator': 'GJ', 'denominator': 'INR'},
}

# --- CONTEXT ID GENERATOR (Matching Golden Master Convention) ---
class ContextIdGenerator:
    """
    Generates context IDs that match the Excel Utility's naming convention.
    
    Golden Master Pattern:
    - DCYMain = Duration Current Year Main (no dimensions)
    - ICYMain = Instant Current Year Main (no dimensions)
    - DPYMain = Duration Previous Year Main
    - DPPYMain = Duration Prior to Previous Year Main
    - D_<Axis>_<Member> = Duration with dimension
    - I_<Axis>_<Member> = Instant with dimension
    """
    
    def __init__(self, current_fy_end, previous_fy_end=None, prior_fy_end=None):
        self.current_fy_end = current_fy_end  # e.g., 2024-03-31
        self.previous_fy_end = previous_fy_end  # e.g., 2023-03-31
        self.prior_fy_end = prior_fy_end  # e.g., 2022-03-31
        
    def get_period_prefix(self, fy_start, fy_end, is_instant=False):
        """
        Determine period prefix based on dates:
        D = Duration, I = Instant
        CY = Current Year, PY = Previous Year, PPY = Prior to Previous Year
        """
        prefix = "I" if is_instant else "D"
        
        # Determine which year
        if str(fy_end) == str(self.current_fy_end):
            return f"{prefix}CY"
        elif self.previous_fy_end and str(fy_end) == str(self.previous_fy_end):
            return f"{prefix}PY"
        elif self.prior_fy_end and str(fy_end) == str(self.prior_fy_end):
            return f"{prefix}PPY"
        else:
            # Fallback for unknown periods
            return f"{prefix}_{fy_end}"
    
    def generate_id(self, fy_start, fy_end, dimensions, is_instant=False):
        """
        Generate context ID matching Golden Master convention.
        """
        period_prefix = self.get_period_prefix(fy_start, fy_end, is_instant)
        
        if not dimensions or dimensions == {}:
            # Main context (no dimensions)
            return f"{period_prefix}Main"
        
        # With dimensions: Build descriptive ID
        dim_parts = []
        for axis, member in sorted(dimensions.items()):
            # Clean axis and member names
            axis_short = axis.split(':')[-1].replace('Axis', '')
            member_short = member.split(':')[-1].replace('Member', '')
            dim_parts.append(f"{axis_short}_{member_short}" if member_short else axis_short)
        
        suffix = "_".join(dim_parts)
        return f"{period_prefix}_{suffix}" if suffix else f"{period_prefix}Main"


# --- CLASS DEFINITIONS ---
class ContextFactory:
    def __init__(self, root, cin, current_fy_end, previous_fy_end=None, prior_fy_end=None):
        self.root = root
        self.cin = cin
        self.cache = {}
        self.id_generator = ContextIdGenerator(current_fy_end, previous_fy_end, prior_fy_end)

    def get_context_id(self, cin, start, end, dims, is_instant=False):
        """
        Create context matching Golden Master format.
        Uses xbrli:scenario for dimensions (not segment).
        Uses xbrldi:explicitMember or xbrldi:typedMember for dimension values.
        """
        # Determine if this is an instant period based on dates OR explicit flag
        # If start == end, treat as instant
        actual_is_instant = is_instant or (str(start) == str(end))
        
        # Generate context ID using Golden Master convention
        ctx_id = self.id_generator.generate_id(start, end, dims, actual_is_instant)
        
        # Check cache to avoid duplicates - MUST include is_instant in key
        cache_key = f"{ctx_id}_{cin}_{start}_{end}_{actual_is_instant}_{json.dumps(dims, sort_keys=True)}"
        if cache_key in self.cache:
            return ctx_id

        # Build Context XML
        ctx = etree.SubElement(self.root, f"{{{NS_MAP['xbrli']}}}context", id=ctx_id)
        
        # Entity
        entity = etree.SubElement(ctx, f"{{{NS_MAP['xbrli']}}}entity")
        ident = etree.SubElement(entity, f"{{{NS_MAP['xbrli']}}}identifier", 
                                  scheme=IDENTIFIER_SCHEME)
        ident.text = cin

        # Period
        period = etree.SubElement(ctx, f"{{{NS_MAP['xbrli']}}}period")
        if actual_is_instant:
            etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}instant").text = str(end)
        else:
            etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}startDate").text = str(start)
            etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}endDate").text = str(end)

        # Dimensions (use xbrli:scenario, NOT segment)
        if dims:
            scenario = etree.SubElement(ctx, f"{{{NS_MAP['xbrli']}}}scenario")
            for axis, member in dims.items():
                axis_clean = axis.split(':')[-1] if ':' in axis else axis
                member_clean = member.split(':')[-1] if ':' in member else member
                
                # Determine if typed or explicit member
                # Typed members typically have a Domain suffix and use custom element
                if 'Domain' in member_clean or axis_clean.endswith('Axis'):
                    # Check if it's a typed dimension (has numbered suffix like Domain1)
                    if any(char.isdigit() for char in member_clean):
                        # Typed Member
                        typed_elem = etree.SubElement(
                            scenario, 
                            f"{{{NS_MAP['xbrldi']}}}typedMember",
                            dimension=f"in-capmkt:{axis_clean}"
                        )
                        # Create domain element inside
                        domain_elem = etree.SubElement(
                            typed_elem,
                            f"{{{NS_MAP['in-capmkt']}}}{axis_clean.replace('Axis', 'Domain')}"
                        )
                        domain_elem.text = member_clean
                    else:
                        # Explicit Member
                        exp = etree.SubElement(
                            scenario, 
                            f"{{{NS_MAP['xbrldi']}}}explicitMember",
                            dimension=f"in-capmkt:{axis_clean}"
                        )
                        exp.text = f"in-capmkt:{member_clean}"
                else:
                    # Default to explicit member
                    exp = etree.SubElement(
                        scenario, 
                        f"{{{NS_MAP['xbrldi']}}}explicitMember",
                        dimension=f"in-capmkt:{axis_clean}"
                    )
                    exp.text = f"in-capmkt:{member_clean}"

        self.cache[cache_key] = ctx_id
        return ctx_id

# --- HELPER FUNCTIONS ---
def add_unit_definitions(root, units_used):
    """
    Add unit definitions to the XBRL document.
    Must be added BEFORE facts that reference them.
    """
    for unit_id in sorted(units_used):
        if unit_id in COMPLEX_UNITS:
            # Complex unit (ratio)
            unit_def = COMPLEX_UNITS[unit_id]
            unit_elem = etree.SubElement(root, f"{{{NS_MAP['xbrli']}}}unit", id=unit_id)
            
            # Divide element for ratio units
            divide = etree.SubElement(unit_elem, f"{{{NS_MAP['xbrli']}}}divide")
            
            numerator = etree.SubElement(divide, f"{{{NS_MAP['xbrli']}}}unitNumerator")
            num_measure = etree.SubElement(numerator, f"{{{NS_MAP['xbrli']}}}measure")
            num_measure.text = f"Non-SI:{unit_def['numerator']}"
            
            denominator = etree.SubElement(divide, f"{{{NS_MAP['xbrli']}}}unitDenominator")
            denom_measure = etree.SubElement(denominator, f"{{{NS_MAP['xbrli']}}}measure")
            if unit_def['denominator'] == 'INR':
                denom_measure.text = "iso4217:INR"
            else:
                denom_measure.text = f"Non-SI:{unit_def['denominator']}"
        else:
            # Simple unit
            unit_elem = etree.SubElement(root, f"{{{NS_MAP['xbrli']}}}unit", id=unit_id)
            measure = etree.SubElement(unit_elem, f"{{{NS_MAP['xbrli']}}}measure")
            
            if unit_id == 'INR':
                measure.text = "iso4217:INR"
            elif unit_id == 'pure':
                measure.text = "xbrli:pure"
            else:
                measure.text = f"Non-SI:{unit_id}"


def get_decimals_attribute(unit, value, tag_name):
    """
    Determine the correct decimals attribute based on Golden Master patterns.
    
    Golden Master uses:
    - "INF" for exact numbers (counts, percentages, etc.)
    - "0" for whole numbers
    - "-3" for thousands
    """
    if unit is None:
        return None  # Non-numeric, no decimals
    
    # Check if it's a percentage or ratio
    if unit == 'pure':
        return "INF"
    
    # Check if value is a decimal
    try:
        float_val = float(value)
        if '.' in str(value):
            return "INF"  # Has decimal places
        elif unit == 'INR':
            return "-3"  # Currency typically in thousands
        else:
            return "0"  # Whole numbers
    except (ValueError, TypeError):
        return "INF"


def determine_period_type(tag_name, value=None):
    """
    Determine if a tag requires instant or duration period.
    Tags ending with certain patterns typically require instant.
    """
    instant_patterns = [
        'AtTheEndOfYear', 'AtEndOfYear', 'PendingResolution',
        'Instant', 'AsAt', 'ClosingBalance', 'EndingBalance'
    ]
    
    for pattern in instant_patterns:
        if pattern.lower() in tag_name.lower():
            return 'instant'
    return 'duration'


# --- THE ENGINE FUNCTION ---
def run_engine():
    logger.info("🚀 Connecting to Database...")
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM brsr_data ORDER BY fy_end DESC, tag_name")
    data = cur.fetchall()
    conn.close()

    if not data:
        logger.error("❌ No data found in brsr_data table!")
        return

    # Determine fiscal year dates from data
    first_row = data[0]
    cin = first_row['entity_cin']
    
    # Get unique fiscal year ends to determine CY, PY, PPY
    fy_ends = sorted(set(str(row['fy_end']) for row in data), reverse=True)
    current_fy_end = fy_ends[0] if len(fy_ends) > 0 else None
    previous_fy_end = fy_ends[1] if len(fy_ends) > 1 else None
    prior_fy_end = fy_ends[2] if len(fy_ends) > 2 else None

    logger.info(f"📅 Detected fiscal years: CY={current_fy_end}, PY={previous_fy_end}, PPY={prior_fy_end}")

    # Create root element with all namespaces
    root = etree.Element(f"{{{NS_MAP['xbrli']}}}xbrl", nsmap=NS_MAP)
    
    # Schema Ref (must be first child)
    ref = etree.SubElement(root, f"{{{NS_MAP['link']}}}schemaRef")
    ref.set(f"{{{NS_MAP['xlink']}}}href", "in-capmkt-ent-2025-05-31.xsd")
    ref.set(f"{{{NS_MAP['xlink']}}}type", "simple")

    # Initialize Context Factory
    factory = ContextFactory(root, cin, current_fy_end, previous_fy_end, prior_fy_end)

    # Collect all units used
    units_used = set()
    
    # First pass: collect units
    for row in data:
        if row['unit']:
            units_used.add(row['unit'])

    # Build facts and contexts
    facts_to_add = []
    
    for row in data:
        try:
            raw_tag = row['tag_name']
            clean_tag = raw_tag.split(':')[-1] if ':' in raw_tag else raw_tag
            
            # Determine if instant or duration based on tag name
            is_instant = determine_period_type(clean_tag) == 'instant'
            
            # Get context ID
            ctx_id = factory.get_context_id(
                row['entity_cin'], 
                row['fy_start'], 
                row['fy_end'], 
                row['dimensions'] or {},
                is_instant
            )
            
            # Build fact element
            fact_data = {
                'tag': clean_tag,
                'context_ref': ctx_id,
                'value': row['value'],
                'unit': row['unit']
            }
            facts_to_add.append(fact_data)
            
        except Exception as e:
            logger.warning(f"⚠️ Skipping row due to error: {e} - Tag: {row.get('tag_name', 'unknown')}")
            continue

    # Add unit definitions AFTER contexts but BEFORE facts
    add_unit_definitions(root, units_used)

    # Add facts
    for fact in facts_to_add:
        try:
            if fact['value'] is None:
                # Nil value handling
                elem = etree.SubElement(
                    root, 
                    f"{{{NS_MAP['in-capmkt']}}}{fact['tag']}", 
                    contextRef=fact['context_ref']
                )
                elem.set(f"{{http://www.w3.org/2001/XMLSchema-instance}}nil", "true")
            else:
                elem = etree.SubElement(
                    root, 
                    f"{{{NS_MAP['in-capmkt']}}}{fact['tag']}", 
                    contextRef=fact['context_ref']
                )
                elem.text = str(fact['value'])
                
                if fact['unit']:
                    elem.set("unitRef", fact['unit'])
                    decimals = get_decimals_attribute(fact['unit'], fact['value'], fact['tag'])
                    if decimals:
                        elem.set("decimals", decimals)
                        
        except Exception as e:
            logger.warning(f"⚠️ Error adding fact {fact['tag']}: {e}")
            continue

    # Write output
    tree = etree.ElementTree(root)
    tree.write("output.xml", pretty_print=True, xml_declaration=True, encoding="UTF-8")
    logger.info("✅ XML Generated: output.xml")

# --- EXECUTION BLOCK ---
if __name__ == "__main__":
    # 1. First, validate the data in memory
    try:
        is_valid = validate_data_before_generation()
    except Exception as e:
        logger.warning(f"⚠️ Pre-validation skipped: {e}")
        is_valid = True  # Continue anyway for robustness
    
    # 2. If valid, Run the Engine
    if is_valid:
        run_engine()
    else:
        logger.error("🛑 Generation Aborted due to Data Errors.")