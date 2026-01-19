import psycopg2
from lxml import etree
import json

# --- CONFIG ---
DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# UPDATE THIS TO YOUR FILE NAME
INPUT_XML_PATH = "./files/nbcc.xml"

def connect_db():
    return psycopg2.connect(**DB_CONFIG)

def ensure_tag_exists(cursor, tag_name):
    """
    If a tag is missing from the dictionary, add it automatically 
    so the import doesn't crash.
    """
    try:
        cursor.execute("SELECT 1 FROM taxonomy_map WHERE tag_name = %s", (tag_name,))
        if cursor.fetchone():
            return

        print(f"🔧 Auto-healing: Adding missing tag '{tag_name}' to dictionary.")
        
        # Insert as a generic string type
        cursor.execute("""
            INSERT INTO taxonomy_map (tag_name, data_type, period_type, required_axis)
            VALUES (%s, 'xbrli:stringItemType', 'duration', NULL)
            ON CONFLICT (tag_name) DO NOTHING;
        """, (tag_name,))
        
    except Exception as e:
        print(f"   Warning: Could not auto-add tag {tag_name}: {e}")

def parse_contexts(root, ns_map):
    """
    Parse all contexts from the XBRL document.
    Golden Master uses xbrli:scenario for dimensions (not segment).
    Supports both explicitMember and typedMember dimensions.
    PRESERVES ORIGINAL ORDER and RAW XML for bit-perfect regeneration.
    """
    contexts = {}
    context_order = []  # Track original order with raw XML
    
    # Broad search for any 'context' tag
    for ctx in root.findall(f".//{{*}}context"):
        c_id = ctx.get("id")
        
        # Store raw XML for bit-perfect regeneration (without namespace declarations)
        raw_xml = etree.tostring(ctx, encoding='unicode')
        # Clean up namespace declarations that lxml adds
        import re
        raw_xml = re.sub(r' xmlns:[^=]+="[^"]*"', '', raw_xml)
        
        context_order.append({'id': c_id, 'xml': raw_xml})  # Preserve order with raw XML
        data = {"dims": {}, "context_id": c_id}
        
        # 1. Entity (CIN)
        entity = ctx.find(f".//{{*}}entity")
        if entity is not None:
            ident = entity.find(f".//{{*}}identifier")
            if ident is not None:
                data['cin'] = ident.text
            
            # Check segment for dimensions (legacy support)
            segment = entity.find(f".//{{*}}segment")
            if segment is not None:
                for explicit in segment.findall(f".//{{*}}explicitMember"):
                    dim = explicit.get("dimension") 
                    val = explicit.text             
                    if dim and val:
                        data['dims'][dim] = val

        # 2. Scenario for dimensions (Golden Master pattern)
        scenario = ctx.find(f".//{{*}}scenario")
        if scenario is not None:
            # Explicit Members (e.g., GenderAxis -> FemaleMember)
            for explicit in scenario.findall(f".//{{*}}explicitMember"):
                dim = explicit.get("dimension") 
                val = explicit.text             
                if dim and val:
                    data['dims'][dim] = val
            
            # Typed Members (e.g., StockExchangeAxis -> StockExchange1)
            for typed in scenario.findall(f".//{{*}}typedMember"):
                dim = typed.get("dimension")
                # The value is in the child element
                for child in typed:
                    val = child.text
                    if dim and val:
                        data['dims'][dim] = val
                        break

        # 3. Period
        period = ctx.find(f".//{{*}}period")
        if period is not None:
            start = period.find(f".//{{*}}startDate")
            end = period.find(f".//{{*}}endDate")
            instant = period.find(f".//{{*}}instant")
            
            if start is not None and end is not None:
                data['start'] = start.text
                data['end'] = end.text
                data['is_instant'] = False
            elif instant is not None:
                data['end'] = instant.text
                data['start'] = instant.text 
                data['is_instant'] = True

        contexts[c_id] = data
    return contexts, context_order  # Return order too

def extract_file_metadata(file_path):
    """
    Extract metadata from the original file for bit-perfect regeneration.
    Includes XML declaration, namespace map, schema reference, and line endings.
    """
    with open(file_path, 'rb') as f:
        raw_content = f.read()
    
    # Detect line ending type
    if b'\r\n' in raw_content:
        line_ending = 'CRLF'
    else:
        line_ending = 'LF'
    
    # Extract XML declaration
    content = raw_content.decode('UTF-8')
    import re
    decl_match = re.match(r'<\?xml[^?]*\?>', content)
    xml_declaration = decl_match.group() if decl_match else '<?xml version="1.0" encoding="UTF-8"?>'
    
    # Check for newline after declaration
    decl_end = content.find('?>') + 2
    if decl_end < len(content):
        if content[decl_end:decl_end+2] == '\r\n':
            xml_declaration += '\r\n'
        elif content[decl_end] == '\n':
            xml_declaration += '\n'
    
    # Extract raw schemaRef element (preserves attribute order)
    schema_ref_match = re.search(r'<link:schemaRef[^>]*/>', content)
    raw_schema_ref = schema_ref_match.group() if schema_ref_match else ''
    
    # Detect unit/decimals attribute order
    # Look for first fact with both attributes
    unit_first = re.search(r'unitRef="[^"]*"\s+decimals="[^"]*"', content)
    decimals_first = re.search(r'decimals="[^"]*"\s+unitRef="[^"]*"', content)
    
    if decimals_first:
        unit_decimals_order = 'decimals_first'
    else:
        unit_decimals_order = 'unitRef_first'
    
    # Detect trailing newline
    has_trailing_newline = content.endswith('\n') or content.endswith('\r\n')
    
    return {
        'xml_declaration': xml_declaration,
        'line_ending': line_ending,
        'raw_schema_ref': raw_schema_ref,
        'unit_decimals_order': unit_decimals_order,
        'has_trailing_newline': has_trailing_newline
    }

def import_xml_to_db():
    print(f"📂 Reading {INPUT_XML_PATH}...")
    try:
        tree = etree.parse(INPUT_XML_PATH)
    except OSError:
        print(f"❌ Error: File '{INPUT_XML_PATH}' not found.")
        return

    # Extract file metadata for bit-perfect regeneration
    metadata = extract_file_metadata(INPUT_XML_PATH)
    print(f"📋 File metadata: line_ending={metadata['line_ending']}")

    root = tree.getroot()
    ns_map = root.nsmap
    if 'xbrli' not in ns_map:
        ns_map['xbrli'] = 'http://www.xbrl.org/2003/instance'

    print("Parsing Contexts...")
    context_map, context_order = parse_contexts(root, ns_map)
    print(f"Found {len(context_map)} unique contexts.")

    # Extract schema reference
    schema_ref_elem = root.find('.//{http://www.xbrl.org/2003/linkbase}schemaRef')
    schema_ref = schema_ref_elem.get('{http://www.w3.org/1999/xlink}href') if schema_ref_elem is not None else ''
    
    # Extract unit definitions (preserving order and raw XML)
    units = root.findall('.//{http://www.xbrl.org/2003/instance}unit')
    unit_definitions = []
    for idx, unit in enumerate(units):
        unit_id = unit.get('id')
        # Get raw XML without namespace declarations
        raw_xml = etree.tostring(unit, encoding='unicode')
        import re
        raw_xml = re.sub(r' xmlns:[^=]+="[^"]*"', '', raw_xml)
        unit_definitions.append({'id': unit_id, 'xml': raw_xml, 'order': idx})
    print(f"Found {len(unit_definitions)} unit definitions.")

    print("Parsing Data Points...")
    conn = connect_db()
    cur = conn.cursor()
    
    # Clean slate (Remove TRUNCATE if you want to keep old data)
    cur.execute("TRUNCATE TABLE brsr_data;")
    cur.execute("TRUNCATE TABLE context_ordering;")
    cur.execute("TRUNCATE TABLE file_metadata;")
    cur.execute("TRUNCATE TABLE unit_definitions;")
    
    # Store file metadata for bit-perfect regeneration
    ns_map_json = json.dumps({k: v for k, v in ns_map.items() if k is not None})
    cur.execute("""
        INSERT INTO file_metadata (xml_declaration, namespace_map, schema_ref, line_ending, raw_schema_ref, unit_decimals_order, has_trailing_newline)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (metadata['xml_declaration'], ns_map_json, schema_ref, metadata['line_ending'], metadata['raw_schema_ref'], metadata['unit_decimals_order'], metadata['has_trailing_newline']))
    
    # Store unit definitions for bit-perfect regeneration
    print("Storing unit definitions...")
    for unit_data in unit_definitions:
        cur.execute("""
            INSERT INTO unit_definitions (unit_id, unit_xml, sort_order)
            VALUES (%s, %s, %s)
            ON CONFLICT (unit_id) DO UPDATE SET unit_xml = EXCLUDED.unit_xml, sort_order = EXCLUDED.sort_order
        """, (unit_data['id'], unit_data['xml'], unit_data['order']))
    
    # Store context ordering for bit-perfect regeneration
    print("Storing context order with raw XML...")
    for idx, ctx_data in enumerate(context_order):
        cur.execute("""
            INSERT INTO context_ordering (context_id, sort_order, context_xml)
            VALUES (%s, %s, %s)
            ON CONFLICT (context_id) DO UPDATE SET sort_order = EXCLUDED.sort_order, context_xml = EXCLUDED.context_xml
        """, (ctx_data['id'], idx, ctx_data['xml']))
    
    facts_count = 0
    fact_order = 0  # Track original fact order
    
    # Iterate over ALL elements - preserving order
    for element in root.iter():
        tag_full = element.tag
        tag_local = etree.QName(element).localname
        
        # Skip XBRL infrastructure elements (check local name to avoid false positives)
        # e.g., "Opportunity" contains "unit" but shouldn't be skipped
        if tag_local in ('context', 'unit', 'schemaRef', 'xbrl'):
            continue
            
        if 'in-capmkt' in tag_full or 'brsr' in tag_full:
            
            db_tag_name = f"in-capmkt:{tag_local}"
            
            value = element.text
            ctx_ref = element.get("contextRef")
            
            if ctx_ref and ctx_ref in context_map:
                ctx_data = context_map[ctx_ref]
                unit_ref = element.get("unitRef")
                decimals = element.get("decimals")  # Extract decimals for bit-perfect output
                dims_json = json.dumps(ctx_data['dims'])
                
                # Auto-fix dictionary
                ensure_tag_exists(cur, db_tag_name)
                
                # Store the original context_id, fact_order, AND decimals for bit-perfect regeneration
                try:
                    query = """
                        INSERT INTO brsr_data 
                        (entity_cin, fy_start, fy_end, tag_name, value, unit, dimensions, context_id, fact_order, decimals)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (entity_cin, fy_end, tag_name, dimensions) 
                        DO UPDATE SET 
                            value = EXCLUDED.value,
                            unit = EXCLUDED.unit,
                            context_id = EXCLUDED.context_id,
                            fact_order = EXCLUDED.fact_order,
                            decimals = EXCLUDED.decimals;
                    """
                    cur.execute(query, (
                        ctx_data.get('cin'),
                        ctx_data.get('start'),
                        ctx_data.get('end'),
                        db_tag_name,
                        value,
                        unit_ref,
                        dims_json,
                        ctx_ref,      # Store original context ID
                        fact_order,   # Store original fact order
                        decimals      # Store original decimals for bit-perfect output
                    ))
                    facts_count += 1
                    fact_order += 1
                except Exception as e:
                    print(f"⚠️ Failed to insert {db_tag_name}: {e}")
                    conn.rollback()
                    continue

    conn.commit()
    conn.close()
    print(f"✅ Success! Cleanly imported {facts_count} facts from XML into Database.")

if __name__ == "__main__":
    import_xml_to_db()