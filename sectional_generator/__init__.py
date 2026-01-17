"""
Sectional XBRL Generator Package
================================

Generate partial XBRL documents for specific BRSR report sections.
"""

from .section_config import (
    SectionType,
    SectionDefinition,
    SECTION_DEFINITIONS,
    SECTION_COMBINATIONS,
    get_section,
    get_combination,
    get_section_tags,
    get_combined_tags,
)

from .sectional_generator import (
    SectionalXBRLGenerator,
    ValidationResult,
    ValidationError,
)

__all__ = [
    # Section config
    "SectionType",
    "SectionDefinition", 
    "SECTION_DEFINITIONS",
    "SECTION_COMBINATIONS",
    "get_section",
    "get_combination",
    "get_section_tags",
    "get_combined_tags",
    
    # Generator
    "SectionalXBRLGenerator",
    "ValidationResult",
    "ValidationError",
]

__version__ = "2.0.0"
