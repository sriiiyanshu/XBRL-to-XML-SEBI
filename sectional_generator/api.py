"""
FastAPI API for Sectional XBRL Generator
=========================================

REST API endpoints for generating partial BRSR XBRL documents.
"""

import os
import sys
from typing import List, Optional
from datetime import datetime
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field

# Add parent and current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sectional_generator import SectionalXBRLGenerator, ValidationResult
from section_config import (
    SectionType, get_section, get_combination, 
    SECTION_DEFINITIONS, SECTION_COMBINATIONS
)

# ============================================================================
# API SETUP
# ============================================================================

app = FastAPI(
    title="BRSR Sectional XBRL Generator API",
    description="Generate partial XBRL documents for specific BRSR report sections",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# ============================================================================
# REQUEST/RESPONSE MODELS
# ============================================================================

class GenerateRequest(BaseModel):
    """Request model for generating sectional XBRL"""
    sections: List[str] = Field(..., description="Sections to include", example=["section_a", "principle_6"])
    output_filename: Optional[str] = Field(None, description="Custom output filename")
    skip_validation: bool = Field(default=False, description="Skip pre-validation (not recommended)")

class ValidateRequest(BaseModel):
    """Request model for validation"""
    sections: List[str] = Field(..., description="Sections to validate")

class ValidationErrorResponse(BaseModel):
    """Single validation error"""
    code: str
    severity: str
    message: str
    tag_name: Optional[str] = None

class ValidationResponse(BaseModel):
    """Validation response"""
    is_valid: bool
    errors: List[ValidationErrorResponse]
    warnings: List[ValidationErrorResponse]
    stats: dict

class GenerateResponse(BaseModel):
    """Generate response"""
    success: bool
    message: str
    output_path: Optional[str] = None
    validation: Optional[ValidationResponse] = None

class SectionInfo(BaseModel):
    """Section information"""
    section_type: str
    name: str
    elr_code: str
    tag_count: int
    sample_tags: List[str]

class SectionsListResponse(BaseModel):
    """Response for listing sections"""
    sections: List[SectionInfo]
    combinations: dict
    total_tags: int

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def parse_sections_list(section_names: List[str]) -> List[SectionType]:
    """Parse section names into SectionType enum values"""
    sections = []
    
    for name in section_names:
        name_lower = name.lower().strip()
        
        # Check if it's a combination
        combo = get_combination(name_lower)
        if combo:
            sections.extend(combo)
            continue
        
        # Check if it's a direct section type
        for section_type in SectionType:
            if section_type.value == name_lower:
                sections.append(section_type)
                break
        else:
            # Try partial match
            matched = False
            for section_type in SectionType:
                if name_lower in section_type.value:
                    sections.append(section_type)
                    matched = True
                    break
            
            if not matched:
                raise ValueError(f"Unknown section: {name}")
    
    # Remove duplicates
    return list(dict.fromkeys(sections))

# ============================================================================
# ENDPOINTS
# ============================================================================

@app.get("/", tags=["Info"])
async def root():
    """API root - health check"""
    return {
        "service": "BRSR Sectional XBRL Generator",
        "status": "running",
        "version": "2.0.0",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/sections", response_model=SectionsListResponse, tags=["Sections"])
async def list_sections():
    """List all available sections and combinations"""
    sections = []
    total_tags = 0
    
    for section_type, section_def in SECTION_DEFINITIONS.items():
        tag_count = len(section_def.tag_names)
        total_tags += tag_count
        sections.append(SectionInfo(
            section_type=section_type.value,
            name=section_def.name,
            elr_code=section_def.elr_code,
            tag_count=tag_count,
            sample_tags=list(section_def.tag_names)[:5]
        ))
    
    combinations = {
        name: [s.value for s in combo]
        for name, combo in SECTION_COMBINATIONS.items()
    }
    
    return SectionsListResponse(
        sections=sections, 
        combinations=combinations,
        total_tags=total_tags
    )

@app.get("/sections/{section_name}", tags=["Sections"])
async def get_section_details(section_name: str):
    """Get details of a specific section"""
    section_name_lower = section_name.lower()
    
    # Check for section type
    for section_type in SectionType:
        if section_type.value == section_name_lower:
            section_def = get_section(section_type)
            return {
                "section_type": section_type.value,
                "name": section_def.name,
                "elr_code": section_def.elr_code,
                "tag_count": len(section_def.tag_names),
                "tags": list(section_def.tag_names)[:100],  # First 100 tags
                "more_tags": len(section_def.tag_names) - 100 if len(section_def.tag_names) > 100 else 0
            }
    
    # Check for combination
    combo = get_combination(section_name_lower)
    if combo:
        return {
            "combination_name": section_name_lower,
            "sections": [s.value for s in combo],
            "section_details": [
                {
                    "type": s.value,
                    "name": get_section(s).name,
                    "tag_count": len(get_section(s).tag_names)
                }
                for s in combo
            ]
        }
    
    raise HTTPException(status_code=404, detail=f"Section '{section_name}' not found")

@app.post("/validate", response_model=ValidationResponse, tags=["Validation"])
async def validate_sections(request: ValidateRequest):
    """Validate data for sectional XBRL generation"""
    try:
        sections = parse_sections_list(request.sections)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    generator = SectionalXBRLGenerator()
    
    try:
        result = generator.validate(sections=sections)
        
        return ValidationResponse(
            is_valid=result.is_valid,
            errors=[
                ValidationErrorResponse(
                    code=e.code,
                    severity=e.severity,
                    message=e.message,
                    tag_name=e.tag_name
                ) for e in result.errors
            ],
            warnings=[
                ValidationErrorResponse(
                    code=w.code,
                    severity=w.severity,
                    message=w.message,
                    tag_name=w.tag_name
                ) for w in result.warnings
            ],
            stats=result.stats
        )
    finally:
        generator.close()

@app.post("/generate", response_model=GenerateResponse, tags=["Generation"])
async def generate_sectional_xbrl(request: GenerateRequest):
    """Generate sectional XBRL document"""
    try:
        sections = parse_sections_list(request.sections)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
    generator = SectionalXBRLGenerator()
    
    try:
        success, result, validation = generator.generate(
            sections=sections,
            output_filename=request.output_filename,
            skip_validation=request.skip_validation
        )
        
        validation_response = None
        if validation:
            validation_response = ValidationResponse(
                is_valid=validation.is_valid,
                errors=[
                    ValidationErrorResponse(
                        code=e.code,
                        severity=e.severity,
                        message=e.message,
                        tag_name=e.tag_name
                    ) for e in validation.errors
                ],
                warnings=[
                    ValidationErrorResponse(
                        code=w.code,
                        severity=w.severity,
                        message=w.message,
                        tag_name=w.tag_name
                    ) for w in validation.warnings
                ],
                stats=validation.stats
            )
        
        return GenerateResponse(
            success=success,
            message="Sectional XBRL generated successfully" if success else result,
            output_path=result if success else None,
            validation=validation_response
        )
    
    finally:
        generator.close()

@app.get("/download/{filename}", tags=["Download"])
async def download_file(filename: str):
    """Download generated XBRL file"""
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    filepath = os.path.join(output_dir, filename)
    
    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail=f"File '{filename}' not found")
    
    return FileResponse(
        path=filepath,
        filename=filename,
        media_type="application/xml"
    )

@app.get("/outputs", tags=["Download"])
async def list_outputs():
    """List all generated output files"""
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    
    if not os.path.exists(output_dir):
        return {"files": []}
    
    files = []
    for filename in os.listdir(output_dir):
        filepath = os.path.join(output_dir, filename)
        if os.path.isfile(filepath):
            stat = os.stat(filepath)
            files.append({
                "filename": filename,
                "size_bytes": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "download_url": f"/download/{filename}"
            })
    
    return {"files": sorted(files, key=lambda x: x["modified"], reverse=True)}


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
