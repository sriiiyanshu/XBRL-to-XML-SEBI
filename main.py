import psycopg2
from psycopg2.extras import RealDictCursor
from lxml import etree
import hashlib
import json
import os

# IMPORT YOUR VALIDATOR
# Make sure pre_validator.py is in the same folder
from pre_validator import validate_data_before_generation

# --- CONFIGURATION ---
DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# SEBI URL (Match your Excel file)
SEBI_URL = "https://www.sebi.gov.in/xbrl/2025-05-31/in-capmkt" 

NS_MAP = {
    'xbrli': 'http://www.xbrl.org/2003/instance',
    'link': 'http://www.xbrl.org/2003/linkbase',
    'xlink': 'http://www.w3.org/1999/xlink',
    'in-capmkt': SEBI_URL,
    'iso4217': 'http://www.xbrl.org/2003/iso4217'
}

# --- CLASS DEFINITIONS ---
class ContextFactory:
    def __init__(self, root):
        self.root = root
        self.cache = {}

    def get_context_id(self, cin, start, end, dims):
        # Create unique hash for this combination
        key_str = f"{cin}_{start}_{end}_{json.dumps(dims, sort_keys=True)}"
        ctx_hash = hashlib.md5(key_str.encode()).hexdigest()[:8]
        ctx_id = f"ctx_{ctx_hash}"

        if ctx_id in self.cache:
            return ctx_id

        # Build Context XML
        ctx = etree.SubElement(self.root, f"{{{NS_MAP['xbrli']}}}context", id=ctx_id)
        entity = etree.SubElement(ctx, f"{{{NS_MAP['xbrli']}}}entity")
        ident = etree.SubElement(entity, f"{{{NS_MAP['xbrli']}}}identifier", scheme="http://www.sebi.gov.in/cin")
        ident.text = cin

        # Dimensions (Axes)
        if dims:
            seg = etree.SubElement(entity, f"{{{NS_MAP['xbrli']}}}segment")
            for axis, member in dims.items():
                axis_clean = axis.split(':')[-1] if ':' in axis else axis
                member_clean = member.split(':')[-1] if ':' in member else member
                
                exp = etree.SubElement(seg, f"{{{NS_MAP['xbrli']}}}explicitMember", dimension=f"in-capmkt:{axis_clean}")
                exp.text = f"in-capmkt:{member_clean}"

        # Period
        period = etree.SubElement(ctx, f"{{{NS_MAP['xbrli']}}}period")
        # Logic for Instant vs Duration (Simplified)
        if start == end: 
             etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}instant").text = str(end)
        else:
             etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}startDate").text = str(start)
             etree.SubElement(period, f"{{{NS_MAP['xbrli']}}}endDate").text = str(end)

        self.cache[ctx_id] = True
        return ctx_id

# --- THE ENGINE FUNCTION (MUST BE DEFINED HERE) ---
def run_engine():
    print("🚀 Connecting to Database...")
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM brsr_data")
    data = cur.fetchall()
    conn.close()

    root = etree.Element(f"{{{NS_MAP['xbrli']}}}xbrl", nsmap=NS_MAP)
    
    # Schema Ref
    ref = etree.SubElement(root, f"{{http://www.xbrl.org/2003/linkbase}}schemaRef")
    ref.set(f"{{http://www.w3.org/1999/xlink}}href", "taxonomy/in-capmkt-ent-2025-05-31.xsd")
    ref.set(f"{{http://www.w3.org/1999/xlink}}type", "simple")

    factory = ContextFactory(root)

    for row in data:
        ctx_id = factory.get_context_id(row['entity_cin'], row['fy_start'], row['fy_end'], row['dimensions'])
        
        raw_tag = row['tag_name']
        clean_tag = raw_tag.split(':')[-1] if ':' in raw_tag else raw_tag
        
        if row['value'] is None:
            elem = etree.SubElement(root, f"{{{NS_MAP['in-capmkt']}}}{clean_tag}", contextRef=ctx_id)
            elem.set(f"{{http://www.w3.org/2001/XMLSchema-instance}}nil", "true")
        else:
            elem = etree.SubElement(root, f"{{{NS_MAP['in-capmkt']}}}{clean_tag}", contextRef=ctx_id)
            elem.text = str(row['value'])
            if row['unit']:
                elem.set("unitRef", row['unit'])
                # Standard convention for currency
                elem.set("decimals", "-3") 

    tree = etree.ElementTree(root)
    tree.write("output.xml", pretty_print=True, xml_declaration=True, encoding="utf-8")
    print("✅ XML Generated: output.xml")

# --- EXECUTION BLOCK ---
if __name__ == "__main__":
    # 1. First, validate the data in memory
    is_valid = validate_data_before_generation()
    
    # 2. If valid, Run the Engine
    if is_valid:
        run_engine()
    else:
        print("🛑 Generation Aborted due to Data Errors.")