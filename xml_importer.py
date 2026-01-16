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
INPUT_XML_PATH = "golden_report_xml.xml"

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
    contexts = {}
    # Broad search for any 'context' tag
    for ctx in root.findall(f".//{{*}}context"):
        c_id = ctx.get("id")
        data = {"dims": {}}
        
        # 1. Entity (CIN)
        entity = ctx.find(f".//{{*}}entity")
        if entity is not None:
            ident = entity.find(f".//{{*}}identifier")
            if ident is not None:
                data['cin'] = ident.text
            
            # 2. Dimensions (Segment)
            segment = entity.find(f".//{{*}}segment")
            if segment is not None:
                for explicit in segment.findall(f".//{{*}}explicitMember"):
                    dim = explicit.get("dimension") 
                    val = explicit.text             
                    data['dims'][dim] = val

        # 3. Period
        period = ctx.find(f".//{{*}}period")
        if period is not None:
            start = period.find(f".//{{*}}startDate")
            end = period.find(f".//{{*}}endDate")
            instant = period.find(f".//{{*}}instant")
            
            if start is not None and end is not None:
                data['start'] = start.text
                data['end'] = end.text
            elif instant is not None:
                data['end'] = instant.text
                data['start'] = instant.text 

        contexts[c_id] = data
    return contexts

def import_xml_to_db():
    print(f"📂 Reading {INPUT_XML_PATH}...")
    try:
        tree = etree.parse(INPUT_XML_PATH)
    except OSError:
        print(f"❌ Error: File '{INPUT_XML_PATH}' not found.")
        return

    root = tree.getroot()
    ns_map = root.nsmap
    if 'xbrli' not in ns_map:
        ns_map['xbrli'] = 'http://www.xbrl.org/2003/instance'

    print("Parsing Contexts...")
    context_map = parse_contexts(root, ns_map)
    print(f"Found {len(context_map)} unique contexts.")

    print("Parsing Data Points...")
    conn = connect_db()
    cur = conn.cursor()
    
    # Clean slate (Remove TRUNCATE if you want to keep old data)
    cur.execute("TRUNCATE TABLE brsr_data;")
    
    facts_count = 0
    
    # Iterate over ALL elements
    for element in root.iter():
        tag_full = element.tag
        
        if 'context' in tag_full or 'unit' in tag_full or 'schemaRef' in tag_full:
            continue
            
        if 'in-capmkt' in tag_full or 'brsr' in tag_full:
            
            tag_only = etree.QName(element).localname
            db_tag_name = f"in-capmkt:{tag_only}"
            
            value = element.text
            ctx_ref = element.get("contextRef")
            
            if ctx_ref and ctx_ref in context_map:
                ctx_data = context_map[ctx_ref]
                unit_ref = element.get("unitRef")
                dims_json = json.dumps(ctx_data['dims'])
                
                # Auto-fix dictionary
                ensure_tag_exists(cur, db_tag_name)
                
                # --- FIX: USE UPSERT TO HANDLE DUPLICATES QUIETLY ---
                try:
                    query = """
                        INSERT INTO brsr_data 
                        (entity_cin, fy_start, fy_end, tag_name, value, unit, dimensions)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (entity_cin, fy_end, tag_name, dimensions) 
                        DO UPDATE SET 
                            value = EXCLUDED.value,
                            unit = EXCLUDED.unit;
                    """
                    cur.execute(query, (
                        ctx_data.get('cin'),
                        ctx_data.get('start'),
                        ctx_data.get('end'),
                        db_tag_name,
                        value,
                        unit_ref,
                        dims_json
                    ))
                    facts_count += 1
                except Exception as e:
                    print(f"⚠️ Failed to insert {db_tag_name}: {e}")
                    conn.rollback()
                    continue

    conn.commit()
    conn.close()
    print(f"✅ Success! Cleanly imported {facts_count} facts from XML into Database.")

if __name__ == "__main__":
    import_xml_to_db()