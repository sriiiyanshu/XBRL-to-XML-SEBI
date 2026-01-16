import psycopg2
from lxml import etree
import os
from decimal import Decimal, InvalidOperation

# --- CONFIGURATION ---
DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# UPDATE PATH to match where you kept the file
CALC_FILE_PATH = "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/BRSR/in-capmkt-cal-2025-05-31.xml"

NS = {
    'link': 'http://www.xbrl.org/2003/linkbase',
    'xlink': 'http://www.w3.org/1999/xlink'
}

def connect_db():
    return psycopg2.connect(**DB_CONFIG)

class CalculationEngine:
    def __init__(self):
        self.rules = {}  # { 'ParentTag': [ ('ChildTag', weight), ... ] }

    def load_rules(self):
        if not os.path.exists(CALC_FILE_PATH):
            print(f"❌ Critical: Calculation file not found at {CALC_FILE_PATH}")
            return

        print(f"📚 Parsing Math Rules: {CALC_FILE_PATH}...")
        tree = etree.parse(CALC_FILE_PATH)
        root = tree.getroot()

        # 1. Map Labels (e.g., "loc_TotalIncome") to Real Tags (e.g., "in-capmkt:TotalIncome")
        label_to_tag = {}
        for loc in root.findall(".//link:loc", NS):
            label = loc.get(f"{{{NS['xlink']}}}label")
            href = loc.get(f"{{{NS['xlink']}}}href")
            
            # href format: "in-capmkt.xsd#TagName"
            if "#" in href:
                raw_tag = href.split("#")[1]
                # Force prefix to match DB
                label_to_tag[label] = f"in-capmkt:{raw_tag}"

        # 2. Extract Summation Rules
        # arc 'from' = Parent (Total), 'to' = Child (Item), 'weight' = Multiplier (1.0 or -1.0)
        count = 0
        for arc in root.findall(".//link:calculationArc", NS):
            parent_label = arc.get(f"{{{NS['xlink']}}}from")
            child_label = arc.get(f"{{{NS['xlink']}}}to")
            weight = float(arc.get("weight", 1.0))

            if parent_label in label_to_tag and child_label in label_to_tag:
                parent = label_to_tag[parent_label]
                child = label_to_tag[child_label]

                if parent not in self.rules:
                    self.rules[parent] = []
                
                self.rules[parent].append((child, weight))
                count += 1
        
        print(f"✅ Loaded {count} calculation relationships.")

    def validate_db(self):
        conn = connect_db()
        cur = conn.cursor()

        # 1. Fetch ALL numeric data
        # We need Context (dimensions, dates) to match parents with children
        print("🔍 Fetching numeric data from Database...")
        cur.execute("""
            SELECT tag_name, value, fy_end, dimensions 
            FROM brsr_data 
            WHERE value ~ '^-?[0-9]+(\.[0-9]+)?$' -- Only numeric rows
        """)
        rows = cur.fetchall()
        
        # 2. Organize Data for fast lookup
        # Key = (TagName, FY_End, DimensionsJSON) -> Value
        data_map = {}
        for tag, val, fy, dims in rows:
            # Create a unique key for the context
            # We sort dimensions to ensure {"A":1, "B":2} == {"B":2, "A":1}
            import json
            dims_key = json.dumps(dims, sort_keys=True)
            key = (tag, str(fy), dims_key)
            try:
                data_map[key] = Decimal(val)
            except:
                pass

        print(f"🛡️ Validating Math on {len(data_map)} data points...")
        errors = []

        # 3. Iterate through every data point that is a "Parent" in our rules
        # We only check if the Parent actually exists in the report.
        for (tag, fy, dims_key), actual_total in data_map.items():
            
            if tag in self.rules:
                # This tag is a Summation (e.g., Total Income)
                # We must calculate its expected value from its children
                children = self.rules[tag]
                
                calculated_total = Decimal(0)
                children_found = False

                for child_tag, weight in children:
                    child_key = (child_tag, fy, dims_key)
                    
                    # If child exists, add it. If not, treat as 0.0 (Standard XBRL rule)
                    child_val = data_map.get(child_key, Decimal(0))
                    if child_key in data_map:
                        children_found = True
                    
                    calculated_total += child_val * Decimal(weight)

                # 4. Compare
                # Only validate if at least one child was present (avoid false positives on empty sections)
                if children_found:
                    # Allow tiny rounding difference (floating point safety)
                    diff = abs(actual_total - calculated_total)
                    if diff > Decimal("0.01"):
                        errors.append(
                            f"❌ Math Error [{tag}]: Reported {actual_total}, "
                            f"Calculated {calculated_total} (Diff: {diff})"
                        )

        conn.close()

        if errors:
            print(f"\n🚫 FOUND {len(errors)} MATH ERRORS:")
            for e in errors[:15]:
                print(e)
            if len(errors) > 15: print("...")
            return False
        else:
            print("\n✅ CALCULATION CHECK PASSED: All totals match their components.")
            return True

if __name__ == "__main__":
    engine = CalculationEngine()
    engine.load_rules()
    engine.validate_db()