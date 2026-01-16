import psycopg2
from lxml import etree
import os

# --- CONFIG ---
DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# The Core Definitions File
XSD_PATH = "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/core/in-capmkt.xsd"

NS_MAP = {
    'xs': 'http://www.w3.org/2001/XMLSchema',
    'xbrli': 'http://www.xbrl.org/2003/instance'
}

def load_schema():
    if not os.path.exists(XSD_PATH):
        print(f"❌ Error: File not found at {XSD_PATH}")
        return

    print(f"📂 Parsing Core Schema: {XSD_PATH}...")
    tree = etree.parse(XSD_PATH)
    root = tree.getroot()
    
    # Find all elements
    elements = root.findall(".//xs:element", namespaces=NS_MAP)
    print(f"🔍 Found {len(elements)} raw definitions.")
    
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    
    success_count = 0
    for el in elements:
        name = el.get("name")
        dtype = el.get("type")
        # Handle namespace for periodType usually in xbrli
        ptype = el.get(f"{{{NS_MAP['xbrli']}}}periodType")
        abstract = el.get("abstract")

        if abstract == "true":
            continue

        if name and dtype:
            # FORCE 'in-capmkt' prefix for consistency
            full_tag = f"in-capmkt:{name}"
            
            try:
                cur.execute("""
                    INSERT INTO taxonomy_map (tag_name, data_type, period_type)
                    VALUES (%s, %s, %s)
                    ON CONFLICT (tag_name) DO UPDATE SET data_type = EXCLUDED.data_type;
                """, (full_tag, dtype, ptype))
                success_count += 1
            except Exception as e:
                print(f"⚠️ Error on {name}: {e}")
                conn.rollback()

    conn.commit()
    conn.close()
    print(f"✅ Loaded {success_count} tags into dictionary.")

if __name__ == "__main__":
    load_schema()