"""
Sectional XBRL Generator for BRSR Reports
==========================================

Generates partial XBRL documents for specific BRSR sections.
Uses exact tag-to-section mapping from SEBI taxonomy.

Supported sections:
- Section A: General Disclosures
- Section B: Management and Process Disclosures
- Principles 1-9: Specific BRSR principles

Usage:
    python sectional_generator.py --sections section_a
    python sectional_generator.py --sections principle_6
    python sectional_generator.py --sections section_a section_b
    python sectional_generator.py --list
"""

import os
import sys
import json
import psycopg2
from psycopg2.extras import RealDictCursor
from typing import List, Dict, Optional, Set, Tuple, Any
from dataclasses import dataclass, field
from datetime import datetime
from collections import OrderedDict

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from section_config import (
    SectionType, SectionDefinition, SECTION_DEFINITIONS,
    get_section, get_combination, get_section_tags, get_combined_tags
)

# ============================================================================
# CONFIGURATION
# ============================================================================

DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

# === GOLDEN MASTER NAMESPACES (EXACT ORDER AND VALUES) ===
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

IDENTIFIER_SCHEME = "https://www.sebi.gov.in/in-capmkt/CorporateIdentityNumber"
SCHEMA_REF = "in-capmkt-ent-2024-04-30.xsd"


# ============================================================================
# VALIDATION
# ============================================================================

@dataclass
class ValidationError:
    """Validation error"""
    code: str
    severity: str  # error, warning, info
    message: str
    tag_name: Optional[str] = None


@dataclass
class ValidationResult:
    """Validation result"""
    is_valid: bool = True
    errors: List[ValidationError] = field(default_factory=list)
    warnings: List[ValidationError] = field(default_factory=list)
    stats: Dict[str, Any] = field(default_factory=dict)
    
    def add_error(self, code: str, message: str, **kwargs):
        self.errors.append(ValidationError(code, "error", message, **kwargs))
        self.is_valid = False
    
    def add_warning(self, code: str, message: str, **kwargs):
        self.warnings.append(ValidationError(code, "warning", message, **kwargs))
    
    def export_report(self, filepath: str):
        """Export validation report"""
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("# Sectional XBRL Validation Report\n\n")
            f.write(f"**Generated:** {datetime.now().isoformat()}\n")
            f.write(f"**Status:** {'✅ PASSED' if self.is_valid else '❌ FAILED'}\n\n")
            
            if self.stats:
                f.write("## Statistics\n\n")
                for key, value in self.stats.items():
                    f.write(f"- **{key}:** {value}\n")
                f.write("\n")
            
            if self.errors:
                f.write("## ❌ Errors\n\n")
                for err in self.errors:
                    f.write(f"- **[{err.code}]** {err.message}")
                    if err.tag_name:
                        f.write(f" (Tag: `{err.tag_name}`)")
                    f.write("\n")
            
            if self.warnings:
                f.write("\n## ⚠️ Warnings\n\n")
                for warn in self.warnings:
                    f.write(f"- **[{warn.code}]** {warn.message}\n")
        
        print(f"📄 Validation report: {filepath}")


# ============================================================================
# SECTIONAL GENERATOR
# ============================================================================

class SectionalXBRLGenerator:
    """Generates partial XBRL documents for specific BRSR sections"""
    
    def __init__(self, db_config: Dict = None):
        self.db_config = db_config or DB_CONFIG
        self.conn = None
    
    def connect(self):
        if not self.conn:
            self.conn = psycopg2.connect(**self.db_config)
    
    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None
    
    def validate(self, sections: List[SectionType]) -> ValidationResult:
        """Validate before generation"""
        result = ValidationResult()
        
        self.connect()
        cur = self.conn.cursor()
        
        try:
            # 1. Check if data exists
            cur.execute("SELECT COUNT(*) FROM brsr_data")
            total_count = cur.fetchone()[0]
            
            if total_count == 0:
                result.add_error("SECT_001", "No data found in brsr_data table")
                return result
            
            result.stats["total_facts_in_db"] = total_count
            
            # 2. Get section tags
            section_tags = get_combined_tags(sections)
            is_full = SectionType.FULL in sections
            
            result.stats["sections_requested"] = [s.value for s in sections]
            result.stats["tags_in_taxonomy"] = len(section_tags) if not is_full else "ALL"
            
            # 3. Count matching facts
            if is_full:
                matching_count = total_count
            else:
                # Match tags (DB has in-capmkt:TagName format)
                tag_list = list(section_tags)
                if tag_list:
                    # Build OR conditions for each tag
                    conditions = []
                    values = []
                    for tag in tag_list:
                        conditions.append("tag_name LIKE %s")
                        values.append(f"%:{tag}")
                    
                    cur.execute(f"""
                        SELECT COUNT(*) FROM brsr_data 
                        WHERE {' OR '.join(conditions)}
                    """, values)
                    matching_count = cur.fetchone()[0]
                else:
                    matching_count = 0
            
            result.stats["matching_facts"] = matching_count
            
            if matching_count == 0:
                result.add_error(
                    "SECT_002",
                    f"No facts found for requested sections"
                )
        finally:
            cur.close()
        
        return result
    
    def _get_tag_local_name(self, full_tag: str) -> str:
        """Extract local name from in-capmkt:TagName"""
        if ':' in full_tag:
            return full_tag.split(':')[-1]
        return full_tag
    
    def _fetch_filtered_facts(self, section_tags: Set[str], is_full: bool) -> List[Dict]:
        """Fetch facts matching section tags"""
        
        self.connect()
        cur = self.conn.cursor(cursor_factory=RealDictCursor)
        
        try:
            if is_full:
                # Fetch all facts
                cur.execute("""
                    SELECT entity_cin, fy_start, fy_end, tag_name, value, unit, 
                           decimals, context_id, dimensions, fact_order
                    FROM brsr_data
                    ORDER BY fact_order
                """)
                return cur.fetchall()
            else:
                # Fetch facts matching section tags
                tag_list = list(section_tags)
                if not tag_list:
                    return []
                
                # Build OR conditions
                conditions = []
                values = []
                for tag in tag_list:
                    conditions.append("tag_name LIKE %s")
                    values.append(f"%:{tag}")
                
                cur.execute(f"""
                    SELECT entity_cin, fy_start, fy_end, tag_name, value, unit, 
                           decimals, context_id, dimensions, fact_order
                    FROM brsr_data
                    WHERE {' OR '.join(conditions)}
                    ORDER BY fact_order
                """, values)
                return cur.fetchall()
        finally:
            cur.close()
    
    def _fetch_all_contexts(self) -> List[Dict]:
        """Fetch all context definitions"""
        self.connect()
        cur = self.conn.cursor(cursor_factory=RealDictCursor)
        
        try:
            cur.execute("""
                SELECT context_id, context_xml, sort_order
                FROM context_ordering
                ORDER BY sort_order
            """)
            return cur.fetchall()
        finally:
            cur.close()
    
    def _fetch_all_units(self) -> List[Dict]:
        """Fetch all unit definitions"""
        self.connect()
        cur = self.conn.cursor(cursor_factory=RealDictCursor)
        
        try:
            cur.execute("""
                SELECT unit_id, unit_xml, sort_order
                FROM unit_definitions
                ORDER BY sort_order
            """)
            return cur.fetchall()
        finally:
            cur.close()
    
    def _fetch_metadata(self) -> Dict:
        """Fetch file metadata"""
        self.connect()
        cur = self.conn.cursor(cursor_factory=RealDictCursor)
        
        try:
            cur.execute("""
                SELECT xml_declaration, namespace_map, schema_ref, 
                       line_ending, raw_schema_ref, has_trailing_newline
                FROM file_metadata
                LIMIT 1
            """)
            row = cur.fetchone()
            
            if row:
                return {
                    "xml_declaration": row["xml_declaration"] or '<?xml version="1.0" encoding="UTF-8"?>',
                    "namespace_map": json.loads(row["namespace_map"]) if row["namespace_map"] else dict(NAMESPACE_MAP),
                    "schema_ref": row["schema_ref"] or SCHEMA_REF,
                    "line_ending": row["line_ending"] or "\n",
                    "raw_schema_ref": row["raw_schema_ref"] or "",
                    "has_trailing_newline": row["has_trailing_newline"] if row["has_trailing_newline"] is not None else True
                }
            
            return {
                "xml_declaration": '<?xml version="1.0" encoding="UTF-8"?>',
                "namespace_map": dict(NAMESPACE_MAP),
                "schema_ref": SCHEMA_REF,
                "line_ending": "\n",
                "raw_schema_ref": "",
                "has_trailing_newline": True
            }
        finally:
            cur.close()
    
    def _build_xbrl_document(
        self,
        facts: List[Dict],
        contexts: List[Dict],
        units: List[Dict],
        metadata: Dict,
        sections: List[SectionType]
    ) -> str:
        """Build XBRL document string"""
        
        line_ending = metadata["line_ending"]
        if line_ending == "CRLF":
            line_ending = "\r\n"
        elif line_ending == "LF":
            line_ending = "\n"
        
        lines = []
        
        # XML Declaration
        lines.append(metadata["xml_declaration"])
        
        # Root element with namespaces
        nsmap = metadata["namespace_map"]
        root_attrs = []
        for prefix, uri in nsmap.items():
            if prefix is None or prefix == "":
                root_attrs.append(f'xmlns="{uri}"')
            else:
                root_attrs.append(f'xmlns:{prefix}="{uri}"')
        
        root_open = "<xbrli:xbrl " + " ".join(root_attrs) + ">"
        lines.append(root_open)
        
        # Schema reference
        if metadata.get("raw_schema_ref"):
            lines.append(metadata['raw_schema_ref'])
        
        # Section comment
        section_names = [get_section(s).name for s in sections if get_section(s)]
        lines.append(f"<!-- SECTIONAL XBRL -->")
        lines.append(f"<!-- Sections: {', '.join(section_names)} -->")
        lines.append(f"<!-- Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} -->")
        lines.append(f"<!-- Facts: {len(facts)} -->")
        
        # Filter contexts and units to only used ones
        used_contexts = {f["context_id"] for f in facts}
        used_units = {f["unit"] for f in facts if f["unit"]}
        
        # Contexts
        for ctx in contexts:
            if ctx["context_id"] in used_contexts:
                lines.append(ctx["context_xml"])
        
        # Units
        for unit in units:
            if unit["unit_id"] in used_units:
                lines.append(unit["unit_xml"])
        
        # Facts
        for fact in facts:
            tag = fact["tag_name"]
            value = fact["value"] if fact["value"] is not None else ""
            context_id = fact["context_id"]
            unit_ref = fact["unit"]
            decimals = fact["decimals"]
            
            attrs = [f'contextRef="{context_id}"']
            if unit_ref:
                attrs.append(f'unitRef="{unit_ref}"')
            if decimals is not None:
                attrs.append(f'decimals="{decimals}"')
            
            attr_str = " ".join(attrs)
            lines.append(f"<{tag} {attr_str}>{value}</{tag}>")
        
        # Close root
        lines.append("</xbrli:xbrl>")
        
        result = line_ending.join(lines)
        
        if metadata.get("has_trailing_newline", True):
            result += line_ending
        
        return result
    
    def generate(
        self,
        sections: List[SectionType],
        output_filename: Optional[str] = None,
        skip_validation: bool = False
    ) -> Tuple[bool, str, Optional[ValidationResult]]:
        """
        Generate sectional XBRL document.
        
        Args:
            sections: List of sections to include
            output_filename: Output filename (optional)
            skip_validation: Skip validation (not recommended)
        
        Returns:
            Tuple of (success, output_path or error, validation_result)
        """
        
        validation_result = None
        
        # 1. Validate
        if not skip_validation:
            print("🔍 Running validation...")
            validation_result = self.validate(sections)
            
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            validation_result.export_report(os.path.join(OUTPUT_DIR, "sectional_validation.md"))
            
            if not validation_result.is_valid:
                print("❌ Validation failed!")
                for err in validation_result.errors:
                    print(f"   [{err.code}] {err.message}")
                return False, "Validation failed", validation_result
            
            print("✅ Validation passed")
        
        try:
            # 2. Get section tags
            section_tags = get_combined_tags(sections)
            is_full = SectionType.FULL in sections
            
            section_names = [get_section(s).name for s in sections if get_section(s)]
            print(f"\n📋 Generating sections:")
            for name in section_names:
                print(f"   • {name}")
            print(f"📋 Tags in taxonomy: {len(section_tags) if not is_full else 'ALL'}")
            
            # 3. Fetch data
            print("\n📥 Fetching data...")
            facts = self._fetch_filtered_facts(section_tags, is_full)
            all_contexts = self._fetch_all_contexts()
            all_units = self._fetch_all_units()
            metadata = self._fetch_metadata()
            
            print(f"   • Facts: {len(facts)}")
            print(f"   • Contexts available: {len(all_contexts)}")
            print(f"   • Units available: {len(all_units)}")
            
            if not facts:
                return False, "No facts found for requested sections", validation_result
            
            # 4. Build XBRL
            print("\n🔧 Building XBRL document...")
            xbrl_content = self._build_xbrl_document(facts, all_contexts, all_units, metadata, sections)
            
            # 5. Write output
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            
            if not output_filename:
                section_suffix = "_".join([s.value for s in sections[:3]])
                output_filename = f"sectional_{section_suffix}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xml"
            
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            
            with open(output_path, 'w', encoding='utf-8', newline='') as f:
                f.write(xbrl_content)
            
            print(f"\n✅ Generated: {output_path}")
            print(f"   File size: {len(xbrl_content):,} bytes")
            
            # Count stats
            used_contexts = len({f["context_id"] for f in facts})
            used_units = len({f["unit"] for f in facts if f["unit"]})
            print(f"   Contexts used: {used_contexts}")
            print(f"   Units used: {used_units}")
            
            return True, output_path, validation_result
            
        except Exception as e:
            import traceback
            error_msg = f"Error: {str(e)}\n{traceback.format_exc()}"
            print(f"❌ {error_msg}")
            return False, error_msg, validation_result
        
        finally:
            self.close()


# ============================================================================
# CLI
# ============================================================================

def print_sections():
    """Print available sections"""
    print("\n" + "=" * 60)
    print("AVAILABLE BRSR SECTIONS")
    print("=" * 60)
    
    print("\n📂 MAIN SECTIONS:")
    print("  section_a    - Section A: General Disclosures")
    print("  section_b    - Section B: Management and Process Disclosures")
    
    print("\n📑 PRINCIPLES (Section C):")
    for i in range(1, 10):
        try:
            section = get_section(SectionType[f"PRINCIPLE_{i}"])
            if section:
                print(f"  principle_{i}  - {section.name} ({len(section.tag_names)} tags)")
        except:
            pass
    
    print("\n🔗 COMBINATIONS:")
    print("  general      - Sections A + B")
    print("  section_c    - All Principles (1-9)")
    print("  environmental- Principle 6")
    print("  social       - Principles 3, 4, 5, 8")
    print("  governance   - Principle 1 + Section B")
    print("  esg          - E + S + G combined")
    print("  full         - Complete BRSR report")
    
    print("\n📝 EXAMPLES:")
    print("  python sectional_generator.py --sections section_a")
    print("  python sectional_generator.py --sections principle_6")
    print("  python sectional_generator.py --sections section_a section_b")
    print("  python sectional_generator.py --sections esg --output esg_report.xml")


def parse_sections(args: List[str]) -> List[SectionType]:
    """Parse section arguments"""
    sections = []
    
    for arg in args:
        arg_lower = arg.lower().strip()
        
        # Check combinations
        combo = get_combination(arg_lower)
        if combo:
            sections.extend(combo)
            continue
        
        # Check section types
        for st in SectionType:
            if st.value == arg_lower:
                sections.append(st)
                break
    
    # Remove duplicates while preserving order
    return list(dict.fromkeys(sections))


def main():
    """CLI entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Generate sectional BRSR XBRL documents",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python sectional_generator.py --sections section_a
  python sectional_generator.py --sections principle_6
  python sectional_generator.py --sections section_a section_b
  python sectional_generator.py --sections esg --output esg_report.xml
  python sectional_generator.py --list
        """
    )
    parser.add_argument("--sections", nargs="+", help="Sections to generate")
    parser.add_argument("--output", type=str, help="Output filename")
    parser.add_argument("--skip-validation", action="store_true", help="Skip validation (not recommended)")
    parser.add_argument("--list", action="store_true", help="List available sections")
    
    args = parser.parse_args()
    
    if args.list:
        print_sections()
        return
    
    if not args.sections:
        print("❌ Required: --sections")
        print("Use --list to see available sections")
        print("\nExample: python sectional_generator.py --sections section_a")
        return
    
    sections = parse_sections(args.sections)
    if not sections:
        print("❌ No valid sections specified")
        print("Use --list to see available sections")
        return
    
    print("\n" + "=" * 60)
    print("SECTIONAL XBRL GENERATOR")
    print("=" * 60)
    
    generator = SectionalXBRLGenerator()
    success, result, validation = generator.generate(
        sections=sections,
        output_filename=args.output,
        skip_validation=args.skip_validation
    )
    
    if success:
        print("\n" + "=" * 60)
        print("✅ GENERATION COMPLETE")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("❌ GENERATION FAILED")
        print("=" * 60)
        print(f"Error: {result}")
        sys.exit(1)


if __name__ == "__main__":
    main()
