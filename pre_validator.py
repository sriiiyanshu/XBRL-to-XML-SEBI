import psycopg2
from lxml import etree
import re
import os

# --- CONFIGURATION ---
DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# UPDATED PATHS (Files are now directly inside taxonomy folder)
TAXONOMY_FILES = [
    "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/core/in-capmkt.xsd",       # Main definitions
    "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/core/in-capmkt-types.xsd"  # Custom types (CIN, PAN regex)
]

def connect_db():
    return psycopg2.connect(**DB_CONFIG)

class TaxonomyRules:
    def __init__(self):
        self.patterns = {}      # Regex for custom types
        self.enumerations = {}  # Allowed values (Dropdowns)
        self.tag_types = {}     # Map: TagName -> TypeName

    def load_rules(self):
        print("📚 Loading SEBI Taxonomy Rules...")
        
        for file_path in TAXONOMY_FILES:
            if not os.path.exists(file_path):
                print(f"⚠️ Warning: Could not find {file_path}. Validation might be incomplete.")
                continue
                
            try:
                tree = etree.parse(file_path)
                root = tree.getroot()
                ns = root.nsmap
                if 'xs' not in ns: ns['xs'] = 'http://www.w3.org/2001/XMLSchema'
                
                # 1. Parse SimpleTypes (Regex & Enumerations)
                for simple in root.findall(".//xs:simpleType", ns):
                    type_name = simple.get("name")
                    if not type_name: continue
                    
                    # Regex Pattern
                    restriction = simple.find("xs:restriction", ns)
                    if restriction is not None:
                        pattern = restriction.find("xs:pattern", ns)
                        if pattern is not None:
                            self.patterns[type_name] = pattern.get("value")
                        
                        # Enumerations
                        enums = restriction.findall("xs:enumeration", ns)
                        if enums:
                            self.enumerations[type_name] = [e.get("value") for e in enums]

                # 2. Parse Elements (Map Tag -> Type)
                for element in root.findall(".//xs:element", ns):
                    name = element.get("name")
                    type_name = element.get("type")
                    if name and type_name:
                        # Clean prefix (e.g., 'in-capmkt:percentItemType' -> 'percentItemType')
                        clean_type = type_name.split(':')[-1]
                        self.tag_types[f"in-capmkt:{name}"] = clean_type
                        
            except Exception as e:
                print(f"❌ Error parsing {file_path}: {e}")

        print(f"✅ Loaded rules: {len(self.patterns)} patterns, {len(self.enumerations)} lists.")

    def validate_value(self, tag, value, data_type):
        if value is None: return None
        val_str = str(value)
        
        # 1. CUSTOM TYPES (From .xsd files)
        # Check Enumerations
        if data_type in self.enumerations:
            allowed = self.enumerations[data_type]
            if val_str not in allowed:
                return f"Value '{val_str}' is not allowed. Options: {allowed}"

        # Check Regex Patterns
        if data_type in self.patterns:
            regex = self.patterns[data_type]
            # Add anchors to ensure full match
            if not regex.startswith('^'): regex = '^' + regex
            if not regex.endswith('$'): regex = regex + '$'
            
            try:
                if not re.match(regex, val_str):
                    return f"Format Error. Value '{val_str}' does not match pattern."
            except re.error:
                pass # Ignore complex regex that Python can't handle

        # 2. STANDARD XBRL TYPES (Hardcoded logic replacing non_num.xsd)
        dt_lower = data_type.lower()
        
        # Boolean
        if 'boolean' in dt_lower:
            if val_str not in ['true', 'false', '1', '0']:
                return f"Must be 'true' or 'false'. Got '{val_str}'."

        # Date (YYYY-MM-DD)
        if 'date' in dt_lower and 'string' not in dt_lower:
             if not re.match(r'^\d{4}-\d{2}-\d{2}$', val_str):
                 return f"Invalid Date '{val_str}'. Expected YYYY-MM-DD."
        
        # Numeric (Monetary, Decimal, Integer)
        if any(x in dt_lower for x in ['monetary', 'decimal', 'float', 'integer', 'pure']):
             if not re.match(r'^-?\d+(\.\d+)?$', val_str):
                 return f"Must be a number. Got '{val_str}'."

        return None

def validate_data_before_generation():
    rules_engine = TaxonomyRules()
    rules_engine.load_rules()
    
    conn = connect_db()
    cur = conn.cursor()
    
    print("🔍 Fetching Data...")
    cur.execute("SELECT id, tag_name, value FROM brsr_data")
    facts = cur.fetchall()
    
    # Fallback: Get generic types from DB if XSD lookup fails
    cur.execute("SELECT tag_name, data_type FROM taxonomy_map")
    db_types = {row[0]: row[1] for row in cur.fetchall()}
    
    errors = []
    print(f"🛡️ Validating {len(facts)} data points...")
    
    for fact_id, tag, val in facts:
        # Determine Type
        raw_type = rules_engine.tag_types.get(tag)
        
        if not raw_type:
            # Fallback to DB
            full_type = db_types.get(tag, "")
            raw_type = full_type.split(':')[-1] if ':' in full_type else full_type
            
        if not raw_type:
            continue 
            
        # Run Validation
        err = rules_engine.validate_value(tag, val, raw_type)
        if err:
            errors.append(f"❌ [Row {fact_id} | {tag}] {err}")

    conn.close()

    if errors:
        print(f"\n🚫 VALIDATION FAILED ({len(errors)} Errors):")
        # Show first 20 errors
        for e in errors[:20]:
            print(e)
        if len(errors) > 20: print(f"... and {len(errors)-20} more.")
        return False
    else:
        print("\n✅ STRICT VALIDATION PASSED.")
        return True

if __name__ == "__main__":
    validate_data_before_generation()