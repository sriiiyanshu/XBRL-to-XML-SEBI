"""
Section Configuration for BRSR XBRL Sectional Generator
========================================================

Defines the structure of BRSR report sections based on actual SEBI taxonomy.
Uses exact tag-to-section mapping from the taxonomy presentation linkbase.
"""

import os
import json
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Set
from enum import Enum

# ============================================================================
# SECTION TYPES - Matches SEBI BRSR Structure
# ============================================================================

class SectionType(Enum):
    """
    BRSR Section Types as defined in SEBI Taxonomy ELR.
    
    [1000] Section A - General Disclosures
    [1100] Section B - Management and Process Disclosures  
    [1200] Principle 1 - Ethics, Transparency & Accountability
    [1300] Principle 2 - Sustainable Products & Services
    [1400] Principle 3 - Employee Wellbeing
    [1500] Principle 4 - Stakeholder Engagement
    [1600] Principle 5 - Human Rights
    [1700] Principle 6 - Environmental Protection
    [1800] Principle 7 - Public Policy Advocacy
    [1900] Principle 8 - Inclusive Growth
    [2000] Principle 9 - Consumer Interest
    """
    SECTION_A = "section_a"
    SECTION_B = "section_b"
    PRINCIPLE_1 = "principle_1"
    PRINCIPLE_2 = "principle_2"
    PRINCIPLE_3 = "principle_3"
    PRINCIPLE_4 = "principle_4"
    PRINCIPLE_5 = "principle_5"
    PRINCIPLE_6 = "principle_6"
    PRINCIPLE_7 = "principle_7"
    PRINCIPLE_8 = "principle_8"
    PRINCIPLE_9 = "principle_9"
    FULL = "full"


@dataclass
class SectionDefinition:
    """Definition of a BRSR section"""
    section_type: SectionType
    name: str
    elr_code: str  # Extended Link Role code from taxonomy
    description: str
    tag_names: List[str] = field(default_factory=list)  # Exact tag names from taxonomy


# ============================================================================
# LOAD TAG MAPPING FROM TAXONOMY
# ============================================================================

def _load_tag_mapping() -> Dict[str, List[str]]:
    """Load the tag mapping from JSON file generated from taxonomy"""
    mapping_file = os.path.join(os.path.dirname(__file__), "section_tag_mapping.json")
    
    if os.path.exists(mapping_file):
        with open(mapping_file, 'r') as f:
            return json.load(f)
    
    # Fallback empty mapping
    return {}


# Global tag mapping
_TAG_MAPPING = _load_tag_mapping()


# ============================================================================
# SECTION DEFINITIONS - From SEBI Taxonomy
# ============================================================================

SECTION_DEFINITIONS: Dict[SectionType, SectionDefinition] = {
    
    SectionType.SECTION_A: SectionDefinition(
        section_type=SectionType.SECTION_A,
        name="Section A: General Disclosures",
        elr_code="[1000]",
        description="""
        General information about the listed entity including:
        - I. Details of the listed entity (CIN, name, address, etc.)
        - II. Products/services sold by the entity
        - III. Operations (locations, markets served)
        - IV. Employees (count, categories, turnover rate)
        - V. Holding, Subsidiary and Associate Companies
        - VI. CSR Details
        - VII. Transparency and Disclosures Compliances
        - VIII. Material responsible business conduct issues
        """,
        tag_names=_TAG_MAPPING.get("Section A general disclosures", [])
    ),
    
    SectionType.SECTION_B: SectionDefinition(
        section_type=SectionType.SECTION_B,
        name="Section B: Management and Process Disclosures",
        elr_code="[1100]",
        description="""
        Policy and management process disclosures including:
        - P1-P9 policy coverage
        - Policy approval by Board
        - Web links to policies
        - National/international codes followed
        - Governance structure for principles
        - Director responsibility statement
        """,
        tag_names=_TAG_MAPPING.get("Section B management and process disclosures", [])
    ),
    
    SectionType.PRINCIPLE_1: SectionDefinition(
        section_type=SectionType.PRINCIPLE_1,
        name="Principle 1: Ethics, Transparency and Accountability",
        elr_code="[1200]",
        description="""
        Businesses should conduct with integrity, ethical, transparent & accountable:
        - Training and awareness programmes
        - Fines/penalties/settlements for corruption/bribery
        - Anti-corruption/anti-bribery policy
        - Conflicts of interest
        - Disciplinary actions
        """,
        tag_names=_TAG_MAPPING.get("Principle 1", [])
    ),
    
    SectionType.PRINCIPLE_2: SectionDefinition(
        section_type=SectionType.PRINCIPLE_2,
        name="Principle 2: Sustainable Products and Services",
        elr_code="[1300]",
        description="""
        Businesses should provide sustainable goods and services:
        - R&D and capex investments for sustainability
        - Sustainable sourcing
        - Life Cycle Assessment (LCA)
        - Extended Producer Responsibility (EPR)
        - Recycled/reused input materials
        """,
        tag_names=_TAG_MAPPING.get("Principle 2", [])
    ),
    
    SectionType.PRINCIPLE_3: SectionDefinition(
        section_type=SectionType.PRINCIPLE_3,
        name="Principle 3: Employee Wellbeing",
        elr_code="[1400]",
        description="""
        Businesses should respect and promote employee wellbeing:
        - Employee/worker welfare measures
        - Accessibility for differently abled
        - Return to work and retention rates
        - Grievance redressal mechanism
        - Health and safety management
        - Work-related injuries and fatalities
        - Complaint mechanisms
        """,
        tag_names=_TAG_MAPPING.get("Principle 3", [])
    ),
    
    SectionType.PRINCIPLE_4: SectionDefinition(
        section_type=SectionType.PRINCIPLE_4,
        name="Principle 4: Stakeholder Engagement",
        elr_code="[1500]",
        description="""
        Businesses should respect interests of and be responsive to stakeholders:
        - Key stakeholder groups identification
        - Vulnerable and marginalized groups
        - Special initiatives for stakeholders
        """,
        tag_names=_TAG_MAPPING.get("Principle 4", [])
    ),
    
    SectionType.PRINCIPLE_5: SectionDefinition(
        section_type=SectionType.PRINCIPLE_5,
        name="Principle 5: Human Rights",
        elr_code="[1600]",
        description="""
        Businesses should respect and promote human rights:
        - Human rights training
        - Minimum wages
        - Remuneration/salary details
        - Complaints on POSH, discrimination, child labour
        - Mechanisms to prevent adverse human rights impacts
        """,
        tag_names=_TAG_MAPPING.get("Principle 5", [])
    ),
    
    SectionType.PRINCIPLE_6: SectionDefinition(
        section_type=SectionType.PRINCIPLE_6,
        name="Principle 6: Environmental Protection",
        elr_code="[1700]",
        description="""
        Businesses should respect and make efforts to protect environment:
        - Energy consumption (renewable/non-renewable)
        - Water withdrawal, consumption, discharge
        - Air emissions (NOx, SOx, PM, etc.)
        - GHG emissions (Scope 1, 2, 3)
        - Waste management (hazardous, non-hazardous)
        - EIA undertakings
        - Biodiversity impact
        - Environmental compliance
        """,
        tag_names=_TAG_MAPPING.get("Principle 6", [])
    ),
    
    SectionType.PRINCIPLE_7: SectionDefinition(
        section_type=SectionType.PRINCIPLE_7,
        name="Principle 7: Public Policy Advocacy",
        elr_code="[1800]",
        description="""
        Businesses should engage in responsible public policy advocacy:
        - Trade and industry associations/chambers
        - Public policy positions
        - Anti-competitive conduct cases
        """,
        tag_names=_TAG_MAPPING.get("Principle 7", [])
    ),
    
    SectionType.PRINCIPLE_8: SectionDefinition(
        section_type=SectionType.PRINCIPLE_8,
        name="Principle 8: Inclusive Growth",
        elr_code="[1900]",
        description="""
        Businesses should promote inclusive growth and equitable development:
        - Social Impact Assessments
        - Local sourcing and procurement
        - Community development programmes
        - CSR projects and beneficiaries
        - Input material sourced from local suppliers
        """,
        tag_names=_TAG_MAPPING.get("Principle 8", [])
    ),
    
    SectionType.PRINCIPLE_9: SectionDefinition(
        section_type=SectionType.PRINCIPLE_9,
        name="Principle 9: Consumer Interest",
        elr_code="[2000]",
        description="""
        Businesses should engage with and provide value to consumers responsibly:
        - Consumer complaint mechanisms
        - Product recall and safety
        - Data privacy
        - Cyber security
        - Product information and labelling
        - Fair advertising
        """,
        tag_names=_TAG_MAPPING.get("Principle 9", [])
    ),
    
    SectionType.FULL: SectionDefinition(
        section_type=SectionType.FULL,
        name="Full BRSR Report",
        elr_code="ALL",
        description="Complete BRSR report with all sections (A, B, P1-P9)",
        tag_names=[]  # Empty means all tags
    ),
}


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_section(section_type: SectionType) -> SectionDefinition:
    """Get section definition by type"""
    return SECTION_DEFINITIONS.get(section_type)


def get_section_by_name(name: str) -> Optional[SectionDefinition]:
    """Get section definition by name (case-insensitive partial match)"""
    name_lower = name.lower()
    for section in SECTION_DEFINITIONS.values():
        if name_lower in section.name.lower():
            return section
    return None


def get_all_sections() -> List[SectionDefinition]:
    """Get all section definitions"""
    return list(SECTION_DEFINITIONS.values())


def get_section_tags(section_type: SectionType) -> Set[str]:
    """Get all tag names for a section"""
    section = get_section(section_type)
    if section:
        return set(section.tag_names)
    return set()


def get_combined_tags(section_types: List[SectionType]) -> Set[str]:
    """Get combined tag names for multiple sections"""
    tags = set()
    for st in section_types:
        tags.update(get_section_tags(st))
    return tags


def find_section_for_tag(tag_name: str) -> Optional[SectionType]:
    """Find which section a tag belongs to"""
    # Remove namespace prefix if present
    clean_tag = tag_name.split(':')[-1] if ':' in tag_name else tag_name
    
    for section_type, section_def in SECTION_DEFINITIONS.items():
        if section_type == SectionType.FULL:
            continue
        if clean_tag in section_def.tag_names:
            return section_type
    return None


# ============================================================================
# PREDEFINED COMBINATIONS
# ============================================================================

SECTION_COMBINATIONS: Dict[str, List[SectionType]] = {
    "general": [SectionType.SECTION_A, SectionType.SECTION_B],
    "section_c": [  # Section C = All Principles
        SectionType.PRINCIPLE_1,
        SectionType.PRINCIPLE_2,
        SectionType.PRINCIPLE_3,
        SectionType.PRINCIPLE_4,
        SectionType.PRINCIPLE_5,
        SectionType.PRINCIPLE_6,
        SectionType.PRINCIPLE_7,
        SectionType.PRINCIPLE_8,
        SectionType.PRINCIPLE_9,
    ],
    "environmental": [SectionType.PRINCIPLE_6],
    "social": [
        SectionType.PRINCIPLE_3,  # Employee Wellbeing
        SectionType.PRINCIPLE_4,  # Stakeholder Engagement
        SectionType.PRINCIPLE_5,  # Human Rights
        SectionType.PRINCIPLE_8,  # Inclusive Growth
    ],
    "governance": [
        SectionType.PRINCIPLE_1,  # Ethics
        SectionType.SECTION_B,    # Management Process
    ],
    "esg": [
        SectionType.PRINCIPLE_6,  # E - Environmental
        SectionType.PRINCIPLE_3,  # S - Social
        SectionType.PRINCIPLE_4,
        SectionType.PRINCIPLE_5,
        SectionType.PRINCIPLE_8,
        SectionType.PRINCIPLE_1,  # G - Governance
        SectionType.SECTION_B,
    ],
}


def get_combination(name: str) -> Optional[List[SectionType]]:
    """Get a predefined section combination"""
    return SECTION_COMBINATIONS.get(name.lower())


# ============================================================================
# STATISTICS
# ============================================================================

def print_section_stats():
    """Print statistics about section-tag mapping"""
    print("=" * 60)
    print("BRSR Section Statistics (from SEBI Taxonomy)")
    print("=" * 60)
    
    total_tags = 0
    for section_type, section_def in SECTION_DEFINITIONS.items():
        if section_type == SectionType.FULL:
            continue
        tag_count = len(section_def.tag_names)
        total_tags += tag_count
        print(f"\n{section_def.elr_code} {section_def.name}")
        print(f"  Tags: {tag_count}")
    
    print(f"\n{'='*60}")
    print(f"Total unique tags across all sections: {total_tags}")


if __name__ == "__main__":
    print_section_stats()
    
    print("\n\nSample tags per section:")
    print("-" * 60)
    for section_type, section_def in SECTION_DEFINITIONS.items():
        if section_type == SectionType.FULL:
            continue
        print(f"\n{section_def.name}:")
        for tag in section_def.tag_names[:5]:
            print(f"  - {tag}")
        if len(section_def.tag_names) > 5:
            print(f"  ... and {len(section_def.tag_names) - 5} more")
