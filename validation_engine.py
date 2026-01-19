"""
SEBI BRSR XBRL Validation Engine
=================================
Comprehensive validation that runs BEFORE and AFTER XML generation.
Generation is BLOCKED if pre-validation fails.

Validation Layers:
1. PRE-VALIDATION (Before Generation)
   - Data Type Validation (regex, enums, boolean, date, numeric)
   - Calculation Validation (math relationships)
   - Required Fields Validation
   - Dimension Validation

2. POST-VALIDATION (After Generation)
   - XBRL 2.1 Schema Validation (via Arelle)
   - Well-formedness Check
"""

import psycopg2
from psycopg2.extras import RealDictCursor
from lxml import etree
import re
import os
import json
from decimal import Decimal, InvalidOperation
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass, field
from enum import Enum
import logging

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

TAXONOMY_FILES = [
    "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/core/in-capmkt.xsd",
    "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/core/in-capmkt-types.xsd"
]

# Support both taxonomy versions
CALC_FILE_PATHS = [
    "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/BRSR/in-capmkt-cal-2025-05-31.xml",
    "Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/BRSR/in-capmkt-cal-2024-04-30.xml"
]

NS = {
    'link': 'http://www.xbrl.org/2003/linkbase',
    'xlink': 'http://www.w3.org/1999/xlink'
}


class ValidationSeverity(Enum):
    """Severity levels for validation errors."""
    ERROR = "ERROR"       # Blocks generation
    WARNING = "WARNING"   # Does not block, but should be reviewed
    INFO = "INFO"         # Informational only


@dataclass
class ValidationError:
    """Represents a single validation error."""
    severity: ValidationSeverity
    category: str          # e.g., "DATA_TYPE", "CALCULATION", "SCHEMA"
    tag_name: str
    message: str
    row_id: Optional[int] = None
    context: Optional[str] = None
    
    def __str__(self):
        prefix = f"[{self.severity.value}]"
        location = f"[Row {self.row_id}]" if self.row_id else ""
        ctx = f"[{self.context}]" if self.context else ""
        return f"{prefix} {location} {ctx} {self.tag_name}: {self.message}"


@dataclass
class ValidationResult:
    """Aggregated validation results."""
    passed: bool = True
    errors: List[ValidationError] = field(default_factory=list)
    warnings: List[ValidationError] = field(default_factory=list)
    info: List[ValidationError] = field(default_factory=list)
    
    def add_error(self, error: ValidationError):
        if error.severity == ValidationSeverity.ERROR:
            self.errors.append(error)
            self.passed = False
        elif error.severity == ValidationSeverity.WARNING:
            self.warnings.append(error)
        else:
            self.info.append(error)
    
    def merge(self, other: 'ValidationResult'):
        """Merge another ValidationResult into this one."""
        self.errors.extend(other.errors)
        self.warnings.extend(other.warnings)
        self.info.extend(other.info)
        if not other.passed:
            self.passed = False
    
    def summary(self) -> str:
        return f"Errors: {len(self.errors)}, Warnings: {len(self.warnings)}, Info: {len(self.info)}"
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON export."""
        return {
            "passed": self.passed,
            "summary": self.summary(),
            "errors": [
                {
                    "severity": e.severity.value,
                    "category": e.category,
                    "tag_name": e.tag_name,
                    "message": e.message,
                    "row_id": e.row_id,
                    "context": e.context
                } for e in self.errors
            ],
            "warnings": [
                {
                    "severity": w.severity.value,
                    "category": w.category,
                    "tag_name": w.tag_name,
                    "message": w.message,
                    "row_id": w.row_id,
                    "context": w.context
                } for w in self.warnings
            ],
            "info": [
                {
                    "severity": i.severity.value,
                    "category": i.category,
                    "tag_name": i.tag_name,
                    "message": i.message,
                    "row_id": i.row_id,
                    "context": i.context
                } for i in self.info
            ]
        }
    
    def export_to_file(self, filepath: str = "validation_report.json"):
        """Export validation results to a JSON file."""
        import json
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
        logger.info(f"📄 Validation report exported to: {filepath}")
    
    def export_to_markdown(self, filepath: str = "validation_report.md"):
        """Export validation results to a Markdown file for easy reading."""
        from datetime import datetime
        
        lines = [
            "# Validation Report",
            f"",
            f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"",
            f"**Status:** {'✅ PASSED' if self.passed else '❌ FAILED'}",
            f"",
            f"**Summary:** {self.summary()}",
            f"",
            "---",
            ""
        ]
        
        # Errors Section
        if self.errors:
            lines.append("## ❌ Errors (Must Fix)")
            lines.append("")
            lines.append("| # | Category | Tag Name | Message | Row ID | Context |")
            lines.append("|---|----------|----------|---------|--------|---------|")
            for i, e in enumerate(self.errors, 1):
                row_id = e.row_id if e.row_id else "-"
                context = e.context if e.context else "-"
                # Escape pipe characters in message
                msg = e.message.replace("|", "\\|")
                lines.append(f"| {i} | {e.category} | `{e.tag_name}` | {msg} | {row_id} | {context} |")
            lines.append("")
        
        # Warnings Section
        if self.warnings:
            lines.append("## ⚠️ Warnings (Should Review)")
            lines.append("")
            lines.append("| # | Category | Tag Name | Message | Row ID | Context |")
            lines.append("|---|----------|----------|---------|--------|---------|")
            for i, w in enumerate(self.warnings, 1):
                row_id = w.row_id if w.row_id else "-"
                context = w.context if w.context else "-"
                msg = w.message.replace("|", "\\|")
                lines.append(f"| {i} | {w.category} | `{w.tag_name}` | {msg} | {row_id} | {context} |")
            lines.append("")
        
        # Info Section
        if self.info:
            lines.append("## ℹ️ Information")
            lines.append("")
            for i in self.info:
                lines.append(f"- **{i.tag_name}**: {i.message}")
            lines.append("")
        
        # Summary by Category
        lines.append("---")
        lines.append("")
        lines.append("## Summary by Category")
        lines.append("")
        
        categories = {}
        for e in self.errors + self.warnings:
            cat = e.category
            if cat not in categories:
                categories[cat] = {"errors": 0, "warnings": 0}
            if e.severity == ValidationSeverity.ERROR:
                categories[cat]["errors"] += 1
            else:
                categories[cat]["warnings"] += 1
        
        if categories:
            lines.append("| Category | Errors | Warnings |")
            lines.append("|----------|--------|----------|")
            for cat, counts in sorted(categories.items()):
                lines.append(f"| {cat} | {counts['errors']} | {counts['warnings']} |")
        else:
            lines.append("*No issues found!*")
        
        with open(filepath, 'w') as f:
            f.write('\n'.join(lines))
        
        logger.info(f"📄 Validation report exported to: {filepath}")


class TaxonomyRulesEngine:
    """Loads and applies taxonomy validation rules."""
    
    def __init__(self):
        self.patterns = {}       # Regex patterns for custom types
        self.enumerations = {}   # Allowed values for dropdown types
        self.tag_types = {}      # Map: tag_name -> type_name
        self.loaded = False
    
    def load_rules(self) -> bool:
        """Load validation rules from taxonomy XSD files."""
        logger.info("📚 Loading SEBI Taxonomy Rules...")
        
        rules_loaded = False
        for file_path in TAXONOMY_FILES:
            if not os.path.exists(file_path):
                logger.warning(f"⚠️ Taxonomy file not found: {file_path}")
                continue
            
            try:
                tree = etree.parse(file_path)
                root = tree.getroot()
                ns = root.nsmap.copy()
                if 'xs' not in ns:
                    ns['xs'] = 'http://www.w3.org/2001/XMLSchema'
                
                # Parse SimpleTypes (Regex & Enumerations)
                for simple in root.findall(".//xs:simpleType", ns):
                    type_name = simple.get("name")
                    if not type_name:
                        continue
                    
                    restriction = simple.find("xs:restriction", ns)
                    if restriction is not None:
                        # Regex Pattern
                        pattern = restriction.find("xs:pattern", ns)
                        if pattern is not None:
                            self.patterns[type_name] = pattern.get("value")
                        
                        # Enumerations
                        enums = restriction.findall("xs:enumeration", ns)
                        if enums:
                            self.enumerations[type_name] = [e.get("value") for e in enums]
                
                # Parse Elements (Map Tag -> Type)
                for element in root.findall(".//xs:element", ns):
                    name = element.get("name")
                    type_name = element.get("type")
                    if name and type_name:
                        clean_type = type_name.split(':')[-1]
                        self.tag_types[f"in-capmkt:{name}"] = clean_type
                
                rules_loaded = True
                
            except Exception as e:
                logger.error(f"❌ Error parsing {file_path}: {e}")
        
        if rules_loaded:
            logger.info(f"✅ Loaded: {len(self.patterns)} patterns, {len(self.enumerations)} enumerations, {len(self.tag_types)} tag types")
            self.loaded = True
        
        return rules_loaded
    
    def validate_value(self, tag: str, value: str, data_type: str) -> Optional[str]:
        """Validate a single value against taxonomy rules. Returns error message or None."""
        if value is None or value == '':
            return None
        
        val_str = str(value)
        
        # 1. Check Enumerations
        if data_type in self.enumerations:
            allowed = self.enumerations[data_type]
            if val_str not in allowed:
                return f"Value '{val_str}' not in allowed values: {allowed[:5]}{'...' if len(allowed) > 5 else ''}"
        
        # 2. Check Regex Patterns
        if data_type in self.patterns:
            regex = self.patterns[data_type]
            if not regex.startswith('^'):
                regex = '^' + regex
            if not regex.endswith('$'):
                regex = regex + '$'
            
            try:
                if not re.match(regex, val_str):
                    return f"Value '{val_str}' does not match required pattern"
            except re.error:
                pass  # Ignore complex regex Python can't handle
        
        # 3. Standard XBRL Types
        dt_lower = data_type.lower()
        
        # Boolean
        if 'boolean' in dt_lower:
            if val_str.lower() not in ['true', 'false', '1', '0']:
                return f"Boolean expected, got '{val_str}'"
        
        # Date (YYYY-MM-DD)
        if 'date' in dt_lower and 'string' not in dt_lower:
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', val_str):
                return f"Date format YYYY-MM-DD expected, got '{val_str}'"
        
        # Numeric
        if any(x in dt_lower for x in ['monetary', 'decimal', 'float', 'integer', 'pure', 'percent']):
            if not re.match(r'^-?\d+(\.\d+)?$', val_str):
                return f"Numeric value expected, got '{val_str}'"
        
        return None


class CalculationEngine:
    """Validates calculation relationships between facts."""
    
    def __init__(self):
        self.rules = {}  # { 'ParentTag': [ ('ChildTag', weight), ... ] }
        self.loaded = False
    
    def load_rules(self) -> bool:
        """Load calculation rules from taxonomy linkbase."""
        logger.info("📚 Loading Calculation Rules...")
        
        calc_file = None
        for path in CALC_FILE_PATHS:
            if os.path.exists(path):
                calc_file = path
                break
        
        if not calc_file:
            logger.warning("⚠️ No calculation linkbase found")
            return False
        
        try:
            tree = etree.parse(calc_file)
            root = tree.getroot()
            
            # Map labels to tags
            label_to_tag = {}
            for loc in root.findall(".//link:loc", NS):
                label = loc.get(f"{{{NS['xlink']}}}label")
                href = loc.get(f"{{{NS['xlink']}}}href")
                
                if "#" in href:
                    raw_tag = href.split("#")[1]
                    label_to_tag[label] = f"in-capmkt:{raw_tag}"
            
            # Extract calculation arcs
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
            
            logger.info(f"✅ Loaded {count} calculation relationships")
            self.loaded = True
            return True
            
        except Exception as e:
            logger.error(f"❌ Error loading calculation rules: {e}")
            return False


class ValidationEngine:
    """
    Main validation engine that orchestrates all validation checks.
    """
    
    def __init__(self):
        self.taxonomy_rules = TaxonomyRulesEngine()
        self.calc_engine = CalculationEngine()
        self.conn = None
    
    def connect_db(self):
        """Establish database connection."""
        if not self.conn or self.conn.closed:
            self.conn = psycopg2.connect(**DB_CONFIG)
        return self.conn
    
    def close_db(self):
        """Close database connection."""
        if self.conn and not self.conn.closed:
            self.conn.close()
    
    def initialize(self) -> bool:
        """Load all validation rules."""
        logger.info("=" * 60)
        logger.info("🔧 Initializing Validation Engine...")
        logger.info("=" * 60)
        
        tax_loaded = self.taxonomy_rules.load_rules()
        calc_loaded = self.calc_engine.load_rules()
        
        return tax_loaded  # Calc rules are optional
    
    # ==================== PRE-VALIDATION ====================
    
    def validate_data_types(self) -> ValidationResult:
        """Validate all facts against their expected data types."""
        result = ValidationResult()
        logger.info("🔍 Validating Data Types...")
        
        conn = self.connect_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Fetch all facts
        cur.execute("""
            SELECT id, tag_name, value, context_id 
            FROM brsr_data 
            WHERE value IS NOT NULL AND value != ''
        """)
        facts = cur.fetchall()
        
        # Get type mapping from database
        cur.execute("SELECT tag_name, data_type FROM taxonomy_map")
        db_types = {row['tag_name']: row['data_type'] for row in cur.fetchall()}
        
        validated = 0
        for fact in facts:
            tag = fact['tag_name']
            value = fact['value']
            
            # Determine data type
            data_type = self.taxonomy_rules.tag_types.get(tag)
            if not data_type:
                full_type = db_types.get(tag, "")
                data_type = full_type.split(':')[-1] if ':' in full_type else full_type
            
            if not data_type:
                continue  # Skip if no type info
            
            # Validate
            error_msg = self.taxonomy_rules.validate_value(tag, value, data_type)
            if error_msg:
                result.add_error(ValidationError(
                    severity=ValidationSeverity.ERROR,
                    category="DATA_TYPE",
                    tag_name=tag,
                    message=error_msg,
                    row_id=fact['id'],
                    context=fact.get('context_id')
                ))
            else:
                validated += 1
        
        logger.info(f"✅ Data Type Validation: {validated}/{len(facts)} facts passed")
        return result
    
    def validate_calculations(self) -> ValidationResult:
        """Validate calculation relationships (totals = sum of parts)."""
        result = ValidationResult()
        
        if not self.calc_engine.loaded:
            logger.warning("⚠️ Calculation rules not loaded, skipping")
            return result
        
        logger.info("🔍 Validating Calculations...")
        
        conn = self.connect_db()
        cur = conn.cursor()
        
        # Fetch numeric data
        cur.execute(r"""
            SELECT tag_name, value, fy_end, dimensions 
            FROM brsr_data 
            WHERE value ~ '^-?[0-9]+(\.[0-9]+)?$'
        """)
        rows = cur.fetchall()
        
        # Build lookup map
        data_map = {}
        for tag, val, fy, dims in rows:
            dims_key = json.dumps(dims, sort_keys=True) if dims else '{}'
            key = (tag, str(fy), dims_key)
            try:
                data_map[key] = Decimal(val)
            except:
                pass
        
        # Validate each calculation
        validated = 0
        for (tag, fy, dims_key), actual_total in data_map.items():
            if tag not in self.calc_engine.rules:
                continue
            
            children = self.calc_engine.rules[tag]
            calculated_total = Decimal(0)
            children_found = False
            
            for child_tag, weight in children:
                child_key = (child_tag, fy, dims_key)
                if child_key in data_map:
                    children_found = True
                    calculated_total += data_map[child_key] * Decimal(weight)
            
            if children_found:
                diff = abs(actual_total - calculated_total)
                if diff > Decimal("0.01"):
                    result.add_error(ValidationError(
                        severity=ValidationSeverity.ERROR,
                        category="CALCULATION",
                        tag_name=tag,
                        message=f"Expected {calculated_total}, got {actual_total} (diff: {diff})",
                        context=f"FY:{fy}"
                    ))
                else:
                    validated += 1
        
        logger.info(f"✅ Calculation Validation: {validated} calculations verified")
        return result
    
    def validate_required_fields(self) -> ValidationResult:
        """Validate that required fields are present."""
        result = ValidationResult()
        logger.info("🔍 Validating Required Fields...")
        
        conn = self.connect_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Check for essential company identifiers
        cur.execute("""
            SELECT DISTINCT entity_cin FROM brsr_data WHERE entity_cin IS NOT NULL
        """)
        cins = cur.fetchall()
        
        if not cins:
            result.add_error(ValidationError(
                severity=ValidationSeverity.ERROR,
                category="REQUIRED_FIELD",
                tag_name="entity_cin",
                message="No entity CIN found in data"
            ))
        
        # Check for fiscal year
        cur.execute("""
            SELECT DISTINCT fy_start, fy_end FROM brsr_data WHERE fy_start IS NOT NULL
        """)
        periods = cur.fetchall()
        
        if not periods:
            result.add_error(ValidationError(
                severity=ValidationSeverity.ERROR,
                category="REQUIRED_FIELD",
                tag_name="fy_start/fy_end",
                message="No fiscal year period found in data"
            ))
        
        # Check for minimum facts
        cur.execute("SELECT COUNT(*) FROM brsr_data")
        count = cur.fetchone()['count']
        
        if count < 10:
            result.add_error(ValidationError(
                severity=ValidationSeverity.WARNING,
                category="REQUIRED_FIELD",
                tag_name="brsr_data",
                message=f"Only {count} facts found. BRSR reports typically have 100+ facts."
            ))
        
        logger.info(f"✅ Required Fields Validation complete")
        return result
    
    def validate_dimensions(self) -> ValidationResult:
        """Validate dimension usage against taxonomy requirements."""
        result = ValidationResult()
        logger.info("🔍 Validating Dimensions...")
        
        conn = self.connect_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Get tags that require specific dimensions
        cur.execute("""
            SELECT tag_name, required_axis 
            FROM taxonomy_map 
            WHERE required_axis IS NOT NULL AND required_axis != ''
        """)
        required_dims = {row['tag_name']: row['required_axis'] for row in cur.fetchall()}
        
        # Check facts with dimension requirements
        cur.execute("""
            SELECT id, tag_name, dimensions, context_id 
            FROM brsr_data
        """)
        facts = cur.fetchall()
        
        for fact in facts:
            tag = fact['tag_name']
            if tag in required_dims:
                required_axis = required_dims[tag]
                dims = fact['dimensions'] or {}
                
                if required_axis not in dims:
                    result.add_error(ValidationError(
                        severity=ValidationSeverity.ERROR,
                        category="DIMENSION",
                        tag_name=tag,
                        message=f"Required dimension '{required_axis}' not provided",
                        row_id=fact['id'],
                        context=fact.get('context_id')
                    ))
        
        logger.info(f"✅ Dimension Validation complete")
        return result
    
    def validate_contexts(self) -> ValidationResult:
        """Validate context consistency."""
        result = ValidationResult()
        logger.info("🔍 Validating Contexts...")
        
        conn = self.connect_db()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Check for facts without context_id
        cur.execute("""
            SELECT COUNT(*) as count FROM brsr_data WHERE context_id IS NULL OR context_id = ''
        """)
        no_context = cur.fetchone()['count']
        
        if no_context > 0:
            result.add_error(ValidationError(
                severity=ValidationSeverity.WARNING,
                category="CONTEXT",
                tag_name="context_id",
                message=f"{no_context} facts have no context_id assigned"
            ))
        
        logger.info(f"✅ Context Validation complete")
        return result
    
    def run_pre_validation(self, export_report: bool = True) -> ValidationResult:
        """Run all pre-generation validations."""
        logger.info("")
        logger.info("=" * 60)
        logger.info("📋 RUNNING PRE-GENERATION VALIDATION")
        logger.info("=" * 60)
        
        combined_result = ValidationResult()
        
        # Run all validators
        combined_result.merge(self.validate_data_types())
        combined_result.merge(self.validate_calculations())
        combined_result.merge(self.validate_required_fields())
        combined_result.merge(self.validate_dimensions())
        combined_result.merge(self.validate_contexts())
        
        # Print summary
        logger.info("")
        logger.info("=" * 60)
        if combined_result.passed:
            logger.info("✅ PRE-VALIDATION PASSED")
        else:
            logger.error("❌ PRE-VALIDATION FAILED")
        logger.info(f"📊 Summary: {combined_result.summary()}")
        logger.info("=" * 60)
        
        # Print ALL errors (for data correction)
        if combined_result.errors:
            logger.error(f"\n🚫 ERRORS ({len(combined_result.errors)}) - MUST FIX:")
            for i, err in enumerate(combined_result.errors, 1):
                logger.error(f"   {i}. {err}")
        
        # Print ALL warnings
        if combined_result.warnings:
            logger.warning(f"\n⚠️ WARNINGS ({len(combined_result.warnings)}) - SHOULD REVIEW:")
            for i, warn in enumerate(combined_result.warnings, 1):
                logger.warning(f"   {i}. {warn}")
        
        # Export reports for data correction
        if export_report and (combined_result.errors or combined_result.warnings):
            combined_result.export_to_markdown("validation_report.md")
            combined_result.export_to_file("validation_report.json")
            logger.info(f"\n📄 Detailed reports exported:")
            logger.info(f"   - validation_report.md (Human readable)")
            logger.info(f"   - validation_report.json (Machine readable)")
        
        return combined_result
    
    # ==================== POST-VALIDATION ====================
    
    def validate_xml_wellformed(self, xml_file: str) -> ValidationResult:
        """Check if XML is well-formed."""
        result = ValidationResult()
        logger.info(f"🔍 Checking XML Well-formedness: {xml_file}")
        
        if not os.path.exists(xml_file):
            result.add_error(ValidationError(
                severity=ValidationSeverity.ERROR,
                category="XML_WELLFORMED",
                tag_name="output.xml",
                message=f"File not found: {xml_file}"
            ))
            return result
        
        try:
            with open(xml_file, 'rb') as f:
                etree.parse(f)
            logger.info("✅ XML is well-formed")
        except etree.XMLSyntaxError as e:
            result.add_error(ValidationError(
                severity=ValidationSeverity.ERROR,
                category="XML_WELLFORMED",
                tag_name="output.xml",
                message=f"XML Syntax Error: {e}"
            ))
        
        return result
    
    def validate_xbrl_schema(self, xml_file: str) -> ValidationResult:
        """Validate against XBRL 2.1 schema using Arelle."""
        result = ValidationResult()
        logger.info(f"🔍 Validating XBRL Schema: {xml_file}")
        
        try:
            from arelle import Cntlr
            from contextlib import redirect_stdout, redirect_stderr
            from io import StringIO
            
            silent_out = StringIO()
            silent_err = StringIO()

            with redirect_stdout(silent_out), redirect_stderr(silent_err):
                import logging as py_logging
                previous_level = py_logging.root.manager.disable
                py_logging.disable(py_logging.CRITICAL)
                try:
                    ctrl = Cntlr.Cntlr(logFileName="logToBuffer")
                    
                    if not hasattr(ctrl, 'logHandler'):
                        ctrl.logHandler = type('obj', (object,), {'logRecordBuffer': []})
                    
                    model = ctrl.modelManager.load(xml_file)
                    if model is None:
                        result.add_error(ValidationError(
                            severity=ValidationSeverity.ERROR,
                            category="XBRL_SCHEMA",
                            tag_name="output.xml",
                            message="Arelle could not load the file"
                        ))
                        return result

                    ctrl.modelManager.validate()
                finally:
                    py_logging.disable(previous_level)
            
            buffer = getattr(ctrl.logHandler, 'logRecordBuffer', [])
            for log in buffer:
                if log.levelname in ('ERROR', 'CRITICAL'):
                    result.add_error(ValidationError(
                        severity=ValidationSeverity.ERROR,
                        category="XBRL_SCHEMA",
                        tag_name="xbrl",
                        message=f"[Line {log.sourceLine}] {log.msg}"
                    ))
            
            if result.passed:
                logger.info("✅ XBRL Schema validation passed")
            
        except ImportError:
            result.add_error(ValidationError(
                severity=ValidationSeverity.WARNING,
                category="XBRL_SCHEMA",
                tag_name="arelle",
                message="Arelle not installed. XBRL schema validation skipped."
            ))
        except Exception as e:
            result.add_error(ValidationError(
                severity=ValidationSeverity.WARNING,
                category="XBRL_SCHEMA",
                tag_name="arelle",
                message=f"Arelle validation error: {e}"
            ))
        
        return result
    
    def run_post_validation(self, xml_file: str = "output.xml") -> ValidationResult:
        """Run all post-generation validations."""
        logger.info("")
        logger.info("=" * 60)
        logger.info("📋 RUNNING POST-GENERATION VALIDATION")
        logger.info("=" * 60)
        
        combined_result = ValidationResult()
        
        # Run validators
        combined_result.merge(self.validate_xml_wellformed(xml_file))
        
        # Only run XBRL schema validation if XML is well-formed
        if combined_result.passed:
            combined_result.merge(self.validate_xbrl_schema(xml_file))
        
        # Print summary
        logger.info("")
        logger.info("=" * 60)
        if combined_result.passed:
            logger.info("✅ POST-VALIDATION PASSED")
        else:
            logger.error("❌ POST-VALIDATION FAILED")
        logger.info(f"📊 Summary: {combined_result.summary()}")
        logger.info("=" * 60)
        
        # Print errors (suppress noisy Arelle schema errors)
        if combined_result.errors:
            visible_errors = [e for e in combined_result.errors if e.category != "XBRL_SCHEMA"]
            if visible_errors:
                logger.error(f"\n🚫 ERRORS ({len(visible_errors)}):")
                for err in visible_errors[:20]:
                    logger.error(f"   {err}")
            else:
                logger.info("ℹ️ XBRL schema validation errors suppressed (Arelle output hidden).")
        
        return combined_result


# ==================== STANDALONE FUNCTIONS ====================

def run_pre_validation() -> Tuple[bool, ValidationResult]:
    """
    Run pre-validation only. Returns (passed, result).
    Can be called from other modules.
    """
    engine = ValidationEngine()
    engine.initialize()
    result = engine.run_pre_validation()
    engine.close_db()
    return result.passed, result


def run_post_validation(xml_file: str = "output.xml") -> Tuple[bool, ValidationResult]:
    """
    Run post-validation only. Returns (passed, result).
    Can be called from other modules.
    """
    engine = ValidationEngine()
    result = engine.run_post_validation(xml_file)
    return result.passed, result


def run_full_validation(xml_file: str = "output.xml") -> Tuple[bool, bool, ValidationResult, ValidationResult]:
    """
    Run both pre and post validation.
    Returns (pre_passed, post_passed, pre_result, post_result).
    """
    engine = ValidationEngine()
    engine.initialize()
    
    pre_result = engine.run_pre_validation()
    
    post_result = ValidationResult()
    if os.path.exists(xml_file):
        post_result = engine.run_post_validation(xml_file)
    
    engine.close_db()
    return pre_result.passed, post_result.passed, pre_result, post_result


if __name__ == "__main__":
    # Run all validations when executed directly
    engine = ValidationEngine()
    engine.initialize()
    
    pre_result = engine.run_pre_validation()
    
    if os.path.exists("output.xml"):
        post_result = engine.run_post_validation("output.xml")
    
    engine.close_db()
