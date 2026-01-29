from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, List, Any, Tuple
import psycopg2
import json
import os

# Import the VALIDATED engine logic
from main_bitperfect import (
    run_engine,
    build_context_xml,
    determine_decimals,
    NAMESPACE_MAP,
    SCHEMA_REF,
    UNIT_DEFINITIONS
)

app = FastAPI(
    title="BRSR XBRL API", 
    version="2.0",
    description="SEBI BRSR XBRL Generation API with Validation"
)

# --- 1. CORS MIDDLEWARE (Critical for Frontend Integration) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace "*" with ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 2. DATABASE CONFIGURATION ---
DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer",
    "password": "sriyanshuazad",
    "host": "localhost"
}

# --- 3. DATA MODELS ---
class BRSRFact(BaseModel):
    tag_name: str               # e.g., "in-capmkt:Turnover"
    value: Optional[str]        # e.g., "500000" or "No"
    unit: Optional[str] = None  # e.g., "INR"
    
    # The Context: Dimensions (e.g., {"in-capmkt:DirectorAxis": "in-capmkt:Director1"})
    dimensions: Dict[str, str] = {}
    
    # Defaults (Can be overridden by frontend)
    entity_cin: str = "L12345MH2025PLC000123"
    fy_start: str = "2024-04-01"
    fy_end: str = "2025-03-31"

class ValidationResponse(BaseModel):
    passed: bool
    error_count: int
    warning_count: int
    errors: List[str] = []
    warnings: List[str] = []

class GenerationResponse(BaseModel):
    success: bool
    message: str
    validation_passed: bool
    file_size: Optional[int] = None

# --- 3B. REQUEST MODELS FOR DIRECT JSON GENERATION ---
class PeriodRange(BaseModel):
    start_date: str
    end_date: str

class MetadataInput(BaseModel):
    entity_cin: Optional[str] = None
    entity_name: Optional[str] = None
    financial_year: Optional[PeriodRange] = None
    previous_year: Optional[PeriodRange] = None

class FactInput(BaseModel):
    tag: Optional[str] = None
    tag_name: Optional[str] = None
    value: Optional[Any] = None
    unit: Optional[str] = None
    decimals: Optional[Any] = None
    dimensions: Optional[Dict[str, str]] = None
    dimension: Optional[Dict[str, str]] = None
    context: Optional[str] = None
    context_id: Optional[str] = None
    period: Optional[str] = None

class GenerateOptions(BaseModel):
    validate: bool = True
    replace_existing: bool = True
    line_ending: str = "LF"

class GenerateXMLRequest(BaseModel):
    entity: Optional[Dict[str, str]] = None
    reporting_period: Optional[Dict[str, Any]] = None
    metadata: Optional[MetadataInput] = None
    facts: List[FactInput]
    options: Optional[GenerateOptions] = None


def _normalize_tag(tag: Optional[str]) -> str:
    if not tag:
        raise HTTPException(status_code=400, detail="Each fact must include 'tag' or 'tag_name'.")
    return tag if tag.startswith("in-capmkt:") else f"in-capmkt:{tag}"


def _normalize_dimensions(fact: FactInput) -> Dict[str, str]:
    if fact.dimensions:
        return fact.dimensions
    if fact.dimension and fact.dimension.get("axis") and fact.dimension.get("member"):
        axis = fact.dimension["axis"]
        member = fact.dimension["member"]
        axis = axis if axis.startswith("in-capmkt:") else f"in-capmkt:{axis}"
        member = member if member.startswith("in-capmkt:") else f"in-capmkt:{member}"
        return {axis: member}
    return {}


def _extract_periods(request: GenerateXMLRequest) -> Tuple[str, str, Optional[str], Optional[str]]:
    current_start = None
    current_end = None
    previous_start = None
    previous_end = None

    if request.metadata:
        if request.metadata.financial_year:
            current_start = request.metadata.financial_year.start_date
            current_end = request.metadata.financial_year.end_date
        if request.metadata.previous_year:
            previous_start = request.metadata.previous_year.start_date
            previous_end = request.metadata.previous_year.end_date

    if request.reporting_period:
        current_year = request.reporting_period.get("current_year")
        previous_year = request.reporting_period.get("previous_year")

        if current_year:
            current_start = current_start or current_year.get("start") or current_year.get("start_date")
            current_end = current_end or current_year.get("end") or current_year.get("end_date")

        if previous_year:
            previous_start = previous_start or previous_year.get("start") or previous_year.get("start_date")
            previous_end = previous_end or previous_year.get("end") or previous_year.get("end_date")

        if request.reporting_period.get("start_date") and request.reporting_period.get("end_date"):
            current_start = current_start or request.reporting_period.get("start_date")
            current_end = current_end or request.reporting_period.get("end_date")

        if request.reporting_period.get("start") and request.reporting_period.get("end"):
            current_start = current_start or request.reporting_period.get("start")
            current_end = current_end or request.reporting_period.get("end")

    if not current_start or not current_end:
        raise HTTPException(status_code=400, detail="Missing reporting period: provide current year start/end dates.")

    return current_start, current_end, previous_start, previous_end


def _extract_entity(request: GenerateXMLRequest) -> Tuple[str, Optional[str]]:
    cin = None
    name = None

    if request.metadata:
        cin = request.metadata.entity_cin
        name = request.metadata.entity_name

    if request.entity:
        cin = cin or request.entity.get("cin")
        name = name or request.entity.get("name")

    if not cin:
        raise HTTPException(status_code=400, detail="Missing entity.cin or metadata.entity_cin")

    return cin, name


def _normalize_value(value: Any) -> Optional[str]:
    if value is None:
        return None
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _resolve_period(period_code: Optional[str], current_start: str, current_end: str,
                    previous_start: Optional[str], previous_end: Optional[str]) -> Tuple[str, str, bool, str]:
    code = (period_code or "CY").upper()

    if code in ("PY", "PREVIOUS", "PREVIOUS_YEAR"):
        if not previous_start or not previous_end:
            raise HTTPException(status_code=400, detail="Previous year period requested but not provided.")
        return previous_start, previous_end, False, "PY"
    if code in ("PY_INSTANT", "PREVIOUS_INSTANT"):
        if not previous_start or not previous_end:
            raise HTTPException(status_code=400, detail="Previous year period requested but not provided.")
        return previous_start, previous_end, True, "PY"
    if code in ("CY_INSTANT", "INSTANT"):
        return current_start, current_end, True, "CY"

    return current_start, current_end, False, "CY"


def _build_context_id(base_type: str, period_label: str, has_dims: bool, counter: int) -> str:
    if not has_dims:
        if base_type == "I":
            return "ICYMain" if period_label == "CY" else "IPYMain"
        return "DCYMain" if period_label == "CY" else "DPYMain"
    return f"{base_type}_{period_label}_{counter}"


def _prepare_database(cur, cin: str, replace_existing: bool):
    if replace_existing:
        cur.execute("TRUNCATE TABLE brsr_data;")
        cur.execute("TRUNCATE TABLE context_ordering;")
        cur.execute("TRUNCATE TABLE file_metadata;")
        cur.execute("TRUNCATE TABLE unit_definitions;")
    else:
        cur.execute("DELETE FROM brsr_data WHERE entity_cin = %s", (cin,))


def _insert_metadata(cur, line_ending: str):
    metadata = {
        "xml_declaration": '<?xml version="1.0" encoding="UTF-8" standalone="no"?>',
        "namespace_map": json.dumps(dict(NAMESPACE_MAP)),
        "schema_ref": SCHEMA_REF,
        "line_ending": line_ending,
        "raw_schema_ref": None,
        "unit_decimals_order": "unitRef_first",
        "has_trailing_newline": True
    }

    cur.execute(
        """
        INSERT INTO file_metadata
        (xml_declaration, namespace_map, schema_ref, line_ending, raw_schema_ref, unit_decimals_order, has_trailing_newline)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """,
        (
            metadata["xml_declaration"],
            metadata["namespace_map"],
            metadata["schema_ref"],
            metadata["line_ending"],
            metadata["raw_schema_ref"],
            metadata["unit_decimals_order"],
            metadata["has_trailing_newline"]
        )
    )


def _insert_units(cur, units: List[str]):
    order = 0
    for unit_id, unit_xml in UNIT_DEFINITIONS.items():
        if unit_id not in units:
            continue
        cur.execute(
            """
            INSERT INTO unit_definitions (unit_id, unit_xml, sort_order)
            VALUES (%s, %s, %s)
            ON CONFLICT (unit_id) DO UPDATE
            SET unit_xml = EXCLUDED.unit_xml,
                sort_order = EXCLUDED.sort_order
            """,
            (unit_id, unit_xml, order)
        )
        order += 1


def _validate_tags(cur, tag_names: List[str]):
    missing = []
    for tag in tag_names:
        cur.execute("SELECT 1 FROM taxonomy_map WHERE tag_name = %s", (tag,))
        if not cur.fetchone():
            missing.append(tag)
    if missing:
        raise HTTPException(status_code=400, detail=f"Invalid tags not found in taxonomy: {missing}")


def _require_full_dataset(cur, tag_names: List[str]):
    cur.execute("SELECT tag_name FROM taxonomy_map")
    required_tags = {row[0] for row in cur.fetchall()}
    provided_tags = set(tag_names)

    missing_tags = sorted(required_tags - provided_tags)
    if missing_tags:
        raise HTTPException(
            status_code=400,
            detail=(
                "Incomplete payload: full BRSR dataset required. "
                f"Missing {len(missing_tags)} tags from taxonomy."
            )
        )


def _seed_default_entity_facts(facts: List[FactInput], cin: str, name: Optional[str],
                               current_start: str, current_end: str,
                               previous_start: Optional[str], previous_end: Optional[str]) -> List[FactInput]:
    existing_tags = {_normalize_tag(f.tag or f.tag_name) for f in facts}
    seed = []

    def _add(tag, value):
        if tag not in existing_tags and value is not None:
            seed.append(FactInput(tag=tag, value=value, period="CY"))

    _add("in-capmkt:CorporateIdentityNumber", cin)
    _add("in-capmkt:NameOfTheCompany", name)
    _add("in-capmkt:DateOfStartOfFinancialYear", current_start)
    _add("in-capmkt:DateOfEndOfFinancialYear", current_end)
    _add("in-capmkt:DateOfStartOfPreviousYear", previous_start)
    _add("in-capmkt:DateOfEndOfPreviousYear", previous_end)

    return seed + facts

# --- 4. ENDPOINTS ---

@app.get("/")
def health_check():
    """Simple check to see if API is online."""
    return {
        "status": "online", 
        "system": "XBRL Engine Ready",
        "version": "2.0",
        "validation": "enabled"
    }

@app.get("/validate", response_model=ValidationResponse)
def validate_data():
    """
    Run validation on current database data WITHOUT generating XML.
    Use this to check data quality before generation.
    """
    try:
        from validation_engine import ValidationEngine
        
        engine = ValidationEngine()
        engine.initialize()
        result = engine.run_pre_validation()
        engine.close_db()
        
        return ValidationResponse(
            passed=result.passed,
            error_count=len(result.errors),
            warning_count=len(result.warnings),
            errors=[str(e) for e in result.errors[:20]],
            warnings=[str(w) for w in result.warnings[:10]]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Validation Error: {e}")

@app.post("/add-fact")
def add_data_point(fact: BRSRFact):
    """
    Saves a single data point. 
    - Validates against Dictionary.
    - Validates data type against taxonomy.
    - Updates if exists, Inserts if new (Upsert).
    """
    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        # A. VALIDATION: Check if tag exists in our Dictionary
        cur.execute("SELECT required_axis, data_type FROM taxonomy_map WHERE tag_name = %s", (fact.tag_name,))
        result = cur.fetchone()
        
        if not result:
            raise HTTPException(status_code=400, detail=f"Invalid Tag: '{fact.tag_name}' not found in taxonomy.")

        required_axis, data_type = result

        # B. VALIDATION: Check for Required Dimensions
        if required_axis:
            if required_axis not in fact.dimensions:
                raise HTTPException(
                    status_code=422, 
                    detail=f"Validation Error: Tag '{fact.tag_name}' requires dimension '{required_axis}'."
                )

        # C. VALIDATION: Check data type (basic validation)
        if fact.value and data_type:
            dt_lower = data_type.lower()
            val = fact.value
            
            # Numeric check
            if any(x in dt_lower for x in ['monetary', 'decimal', 'integer', 'pure']):
                import re
                if not re.match(r'^-?\d+(\.\d+)?$', val):
                    raise HTTPException(
                        status_code=422,
                        detail=f"Validation Error: Tag '{fact.tag_name}' expects numeric value, got '{val}'"
                    )
            
            # Boolean check
            if 'boolean' in dt_lower:
                if val.lower() not in ['true', 'false', '1', '0']:
                    raise HTTPException(
                        status_code=422,
                        detail=f"Validation Error: Tag '{fact.tag_name}' expects boolean, got '{val}'"
                    )

        # D. THE UPSERT QUERY
        dims_json = json.dumps(fact.dimensions)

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
            fact.entity_cin, fact.fy_start, fact.fy_end, 
            fact.tag_name, fact.value, fact.unit, dims_json
        ))
        
        conn.commit()
        return {"status": "success", "message": f"Saved {fact.tag_name}", "mode": "upsert"}

    except psycopg2.Error as e:
        if conn: conn.rollback()
        raise HTTPException(status_code=500, detail=f"Database Error: {e}")
    finally:
        if conn: conn.close()

@app.get("/generate-report", response_model=GenerationResponse)
def generate_xbrl(skip_validation: bool = False):
    """
    Triggers the Engine to build the XML file from DB data.
    
    - By default, runs validation BEFORE and AFTER generation.
    - Generation is BLOCKED if validation fails.
    - Use skip_validation=true to bypass (NOT RECOMMENDED).
    
    Returns generation status. Use /download-report to get the file.
    """
    try:
        print("🔄 API Triggering Validated Engine...")
        
        # Run the validated engine
        success = run_engine(skip_validation=skip_validation)
        
        output_file = "output.xml"
        file_size = None
        
        if os.path.exists(output_file):
            file_size = os.path.getsize(output_file)
        
        if success:
            return GenerationResponse(
                success=True,
                message="XBRL generated successfully with validation",
                validation_passed=True,
                file_size=file_size
            )
        else:
            return GenerationResponse(
                success=False,
                message="Generation failed due to validation errors. Run /validate for details.",
                validation_passed=False,
                file_size=file_size
            )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download-report")
def download_report():
    """
    Download the generated XBRL file.
    Must run /generate-report first.
    """
    output_file = "output.xml"
    
    if not os.path.exists(output_file):
        raise HTTPException(
            status_code=404, 
            detail="No report found. Run /generate-report first."
        )
    
    with open(output_file, "rb") as f:
        xml_content = f.read()
    
    return Response(
        content=xml_content, 
        media_type="application/xml", 
        headers={"Content-Disposition": "attachment; filename=brsr_report.xml"}
    )

@app.get("/validation-status")
def get_validation_status():
    """
    Get the current validation configuration status.
    """
    from main_bitperfect import SKIP_PRE_VALIDATION, SKIP_POST_VALIDATION, STRICT_MODE
    
    return {
        "pre_validation_enabled": not SKIP_PRE_VALIDATION,
        "post_validation_enabled": not SKIP_POST_VALIDATION,
        "strict_mode": STRICT_MODE,
        "description": {
            "pre_validation": "Validates data types, calculations, required fields before generation",
            "post_validation": "Validates XML well-formedness and XBRL schema after generation",
            "strict_mode": "If true, generation fails on ANY validation error"
        }
    }


@app.post("/api/generate-xml")
def generate_xml_direct(request: GenerateXMLRequest):
    """
    Generate XBRL XML directly from structured JSON input.
    Supports:
    - api_request_schema.json (entity/reporting_period/facts)
    - brsr_tagwise_template.json (metadata/facts)
    """
    conn = None
    try:
        cin, entity_name = _extract_entity(request)
        fy_start, fy_end, py_start, py_end = _extract_periods(request)

        options = request.options or GenerateOptions()
        options.validate = True

        normalized_facts = _seed_default_entity_facts(
            request.facts,
            cin,
            entity_name,
            fy_start,
            fy_end,
            py_start,
            py_end
        )

        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        _prepare_database(cur, cin, options.replace_existing)
        _insert_metadata(cur, options.line_ending)

        # Validate tags before inserting
        tag_names = [_normalize_tag(f.tag or f.tag_name) for f in normalized_facts]
        _validate_tags(cur, tag_names)
        _require_full_dataset(cur, tag_names)

        context_map = {}
        context_order = []
        fact_order = 0
        used_units = set()
        context_counter = 1

        for fact in normalized_facts:
            tag_name = _normalize_tag(fact.tag or fact.tag_name)
            dimensions = _normalize_dimensions(fact)
            value = _normalize_value(fact.value)
            unit = fact.unit
            decimals = fact.decimals

            if unit:
                used_units.add(unit)
                if unit not in UNIT_DEFINITIONS:
                    raise HTTPException(status_code=400, detail=f"Unsupported unit: {unit}")

            ctx_id = fact.context_id or fact.context
            fy_start_row, fy_end_row, is_instant, period_label = _resolve_period(
                fact.period,
                fy_start,
                fy_end,
                py_start,
                py_end
            )

            if not ctx_id:
                ctx_id = _build_context_id("I" if is_instant else "D", period_label, bool(dimensions), context_counter)
                context_counter += 1

            context_key = (ctx_id, fy_start_row, fy_end_row, json.dumps(dimensions, sort_keys=True))
            if context_key not in context_map:
                context_xml = build_context_xml(ctx_id, cin, fy_start_row, fy_end_row, dimensions)
                context_map[context_key] = context_xml
                context_order.append((ctx_id, context_xml))

            if decimals is None and unit:
                decimals = determine_decimals(value, unit, tag_name)

            cur.execute(
                """
                INSERT INTO brsr_data
                (entity_cin, fy_start, fy_end, tag_name, value, unit, dimensions, context_id, fact_order, decimals)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (entity_cin, fy_end, tag_name, dimensions)
                DO UPDATE SET
                    value = EXCLUDED.value,
                    unit = EXCLUDED.unit,
                    context_id = EXCLUDED.context_id,
                    fact_order = EXCLUDED.fact_order,
                    decimals = EXCLUDED.decimals
                """,
                (
                    cin,
                    fy_start_row,
                    fy_end_row,
                    tag_name,
                    value,
                    unit,
                    json.dumps(dimensions),
                    ctx_id,
                    fact_order,
                    str(decimals) if decimals is not None else None
                )
            )
            fact_order += 1

        # Insert contexts
        for idx, (ctx_id, ctx_xml) in enumerate(context_order):
            cur.execute(
                """
                INSERT INTO context_ordering (context_id, sort_order, context_xml)
                VALUES (%s, %s, %s)
                ON CONFLICT (context_id) DO UPDATE
                SET sort_order = EXCLUDED.sort_order,
                    context_xml = EXCLUDED.context_xml
                """,
                (ctx_id, idx, ctx_xml)
            )

        # Insert unit definitions used
        ordered_units = [unit for unit in UNIT_DEFINITIONS.keys() if unit in used_units]
        _insert_units(cur, ordered_units)

        conn.commit()
        cur.close()

        # Generate XML using main engine (it reads from DB)
        output_file = "output.xml"
        original_cwd = os.getcwd()
        os.chdir(os.path.dirname(os.path.abspath(__file__)))
        try:
            success = run_engine(skip_validation=not options.validate)
        finally:
            os.chdir(original_cwd)

        if not success:
            raise HTTPException(status_code=500, detail="Generation failed - check validation errors")

        base_dir = os.path.dirname(os.path.abspath(__file__))
        output_candidates = [
            os.path.join(base_dir, output_file),
            os.path.join(base_dir, "output", output_file)
        ]

        for output_path in output_candidates:
            if os.path.exists(output_path):
                with open(output_path, "r", encoding="utf-8") as f:
                    xml_content = f.read()

                return Response(
                    content=xml_content,
                    media_type="application/xml",
                    headers={"Content-Disposition": f"attachment; filename=brsr_{cin}.xml"}
                )
        raise HTTPException(status_code=500, detail="XML file was not generated")

    except HTTPException:
        raise
    except Exception as e:
        if conn:
            conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    import uvicorn
    # Run on 0.0.0.0 to be accessible on your local network/frontend
    uvicorn.run(app, host="0.0.0.0", port=8001)