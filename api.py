from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict
import psycopg2
import json
import os

# Import the engine logic to trigger generation
from main import run_engine

app = FastAPI(title="BRSR XBRL API", version="1.0")

# --- 1. CORS MIDDLEWARE (Critical for Frontend Integration) ---
# Allows your React/Angular app running on a different port to talk to this API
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

# --- 3. DATA MODEL (The Input Schema) ---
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

# --- 4. ENDPOINTS ---

@app.get("/")
def health_check():
    """Simple check to see if API is online."""
    return {"status": "online", "system": "XBRL Engine Ready"}

@app.post("/add-fact")
def add_data_point(fact: BRSRFact):
    """
    Saves a single data point. 
    - Validates against Dictionary.
    - Updates if exists, Inserts if new (Upsert).
    """
    conn = None
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        # A. VALIDATION: Check if tag exists in our Dictionary
        cur.execute("SELECT required_axis FROM taxonomy_map WHERE tag_name = %s", (fact.tag_name,))
        result = cur.fetchone()
        
        if not result:
            raise HTTPException(status_code=400, detail=f"Invalid Tag: '{fact.tag_name}' not found in taxonomy.")

        # B. VALIDATION: Check for Required Dimensions (The "Strict Mode")
        required_axis = result[0]
        if required_axis:
            # If the database says this tag needs an Axis, check if user provided it
            if required_axis not in fact.dimensions:
                raise HTTPException(
                    status_code=422, 
                    detail=f"Validation Error: Tag '{fact.tag_name}' requires dimension '{required_axis}'."
                )

        # C. THE UPSERT QUERY
        # Converts dict dimensions to JSON string for Postgres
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

@app.get("/generate-report")
def generate_xbrl():
    """
    Triggers the Engine (main.py) to build the XML file from DB data.
    Returns the file as a downloadable attachment.
    """
    try:
        # 1. Trigger the logic from main.py
        print("🔄 API Triggering Engine...")
        run_engine()
        
        # 2. Verify Output
        output_file = "output.xml"
        if not os.path.exists(output_file):
            raise HTTPException(status_code=500, detail="Generation failed: Output file not created.")

        # 3. Return File
        with open(output_file, "r") as f:
            xml_content = f.read()
            
        return Response(
            content=xml_content, 
            media_type="application/xml", 
            headers={"Content-Disposition": "attachment; filename=brsr_report_2025.xml"}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Run on 0.0.0.0 to be accessible on your local network/frontend
    uvicorn.run(app, host="0.0.0.0", port=8000)