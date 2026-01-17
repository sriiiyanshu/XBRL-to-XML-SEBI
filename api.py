from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, List
import psycopg2
import json
import os

# Import the VALIDATED engine logic
from main_bitperfect import run_engine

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


if __name__ == "__main__":
    import uvicorn
    # Run on 0.0.0.0 to be accessible on your local network/frontend
    uvicorn.run(app, host="0.0.0.0", port=8000)