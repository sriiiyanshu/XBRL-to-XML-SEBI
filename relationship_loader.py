import psycopg2
from lxml import etree
import os

DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# The Logic File
DEF_PATH = "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/BRSR/in-capmkt-def-2025-05-31.xml"

NS = {
    'xlink': 'http://www.w3.org/1999/xlink',
    'link': 'http://www.xbrl.org/2003/linkbase'
}

def load_relationships():
    if not os.path.exists(DEF_PATH):
        print(f"❌ File not found: {DEF_PATH}")
        return

    print(f"🔗 Parsing Relationships: {DEF_PATH}...")
    tree = etree.parse(DEF_PATH)
    root = tree.getroot()

    # 1. Map Labels to Tags
    loc_map = {}
    for loc in root.findall(".//link:loc", NS):
        label = loc.get(f"{{{NS['xlink']}}}label")
        href = loc.get(f"{{{NS['xlink']}}}href")
        if "#" in href:
            raw = href.split("#")[1]
            loc_map[label] = f"in-capmkt:{raw}"

    # 2. Find Table -> Axis Links
    cube_to_dim = {}
    for arc in root.findall(".//link:definitionArc", NS):
        role = arc.get(f"{{{NS['xlink']}}}arcrole")
        if "hypercube-dimension" in role:
            t_label = arc.get(f"{{{NS['xlink']}}}from")
            a_label = arc.get(f"{{{NS['xlink']}}}to")
            if t_label in loc_map and a_label in loc_map:
                cube_to_dim[loc_map[t_label]] = loc_map[a_label]

    # 3. Find Tag -> Table Links & Update DB
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    updates = 0

    for arc in root.findall(".//link:definitionArc", NS):
        role = arc.get(f"{{{NS['xlink']}}}arcrole")
        if "/all" in role or "essence-alias" in role:
            tag_lbl = arc.get(f"{{{NS['xlink']}}}from")
            tbl_lbl = arc.get(f"{{{NS['xlink']}}}to")
            
            if tag_lbl in loc_map and tbl_lbl in loc_map:
                data_tag = loc_map[tag_lbl]
                table_tag = loc_map[tbl_lbl]
                
                if table_tag in cube_to_dim:
                    required_axis = cube_to_dim[table_tag]
                    cur.execute("""
                        UPDATE taxonomy_map SET required_axis = %s 
                        WHERE tag_name = %s
                    """, (required_axis, data_tag))
                    updates += 1

    conn.commit()
    conn.close()
    print(f"✅ Updated {updates} tags with strict Axis validation rules.")

if __name__ == "__main__":
    load_relationships()