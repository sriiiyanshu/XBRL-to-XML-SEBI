# Sectional XBRL Generator for BRSR

A mini-project for generating **partial/sectional XBRL documents** from BRSR (Business Responsibility and Sustainability Reporting) data.

## Overview

This tool allows you to generate XBRL documents for specific sections of the BRSR report instead of the full report. Useful for:

- **Incremental validation** - Validate one section at a time
- **Section-specific analysis** - Focus on Environmental (P6), Social (P3-5, P8), or Governance (P1) disclosures
- **Frontend integration** - Allow users to fill and validate sections independently
- **Debugging** - Isolate issues to specific sections
- **ESG Reporting** - Generate Environmental, Social, and Governance combined reports

## Key Features

- **Exact Taxonomy Mapping** - Uses the official SEBI BRSR taxonomy (2025-05-31)
- **1073+ Tags** - Complete mapping of all BRSR tags to their sections
- **Pre-generation Validation** - Validates data before generating output
- **ESG Combinations** - Built-in presets for ESG reporting

## Available Sections

### Main Sections (from SEBI Taxonomy)

| Section     | ELR Code | Tags | Description                                                  |
| ----------- | -------- | ---- | ------------------------------------------------------------ |
| `section_a` | [1000]   | 542  | General Disclosures (Company details, operations, employees) |
| `section_b` | [1100]   | 33   | Management and Process Disclosures                           |

### Individual Principles (Section C)

| Section       | ELR Code | Tags | Description                             |
| ------------- | -------- | ---- | --------------------------------------- |
| `principle_1` | [1200]   | 77   | Ethics, Transparency and Accountability |
| `principle_2` | [1300]   | 39   | Sustainable Products and Services       |
| `principle_3` | [1400]   | 71   | Employee Wellbeing                      |
| `principle_4` | [1500]   | 13   | Stakeholder Engagement                  |
| `principle_5` | [1600]   | 48   | Human Rights                            |
| `principle_6` | [1700]   | 168  | Environmental Protection                |
| `principle_7` | [1800]   | 12   | Public Policy Advocacy                  |
| `principle_8` | [1900]   | 43   | Inclusive Growth                        |
| `principle_9` | [2000]   | 27   | Consumer Interest                       |

### Predefined Combinations

| Combination     | Sections Included                    |
| --------------- | ------------------------------------ |
| `environmental` | Principle 6                          |
| `social`        | Principles 3, 4, 5, 8                |
| `governance`    | Principle 1 + Section B              |
| `esg`           | All ESG-related sections (E + S + G) |
| `general`       | Sections A + B                       |
| `section_c`     | All 9 principles                     |
| `full`          | Complete BRSR report                 |

## Installation

```bash
# From the main project directory
cd sectional_generator

# Install dependencies (if not already installed)
pip install psycopg2-binary lxml fastapi uvicorn pydantic
```

## Usage

### CLI Usage

```bash
# List available sections
python sectional_generator.py --list

# Generate Section A only
python sectional_generator.py --cin L24100MH1965PLC013089 --sections section_a

# Generate specific principles
python sectional_generator.py --cin L24100MH1965PLC013089 --sections principle_1 principle_6

# Generate ESG combination
python sectional_generator.py --cin L24100MH1965PLC013089 --sections esg

# Generate with custom financial year
python sectional_generator.py \
  --cin L24100MH1965PLC013089 \
  --fy-start 2022-04-01 \
  --fy-end 2023-03-31 \
  --sections section_a section_b

# Skip validation (not recommended)
python sectional_generator.py --cin L24100MH1965PLC013089 --sections full --skip-validation
```

### API Usage

Start the API server:

```bash
python api.py
# Server runs on http://localhost:8001
```

#### Endpoints

| Method | Endpoint               | Description                 |
| ------ | ---------------------- | --------------------------- |
| GET    | `/`                    | Health check                |
| GET    | `/sections`            | List all available sections |
| GET    | `/sections/{name}`     | Get section details         |
| POST   | `/validate`            | Validate data for sections  |
| POST   | `/generate`            | Generate sectional XBRL     |
| GET    | `/outputs`             | List generated files        |
| GET    | `/download/{filename}` | Download generated file     |

#### API Examples

**List sections:**

```bash
curl http://localhost:8001/sections
```

**Validate data:**

```bash
curl -X POST http://localhost:8001/validate \
  -H "Content-Type: application/json" \
  -d '{
    "entity_cin": "L24100MH1965PLC013089",
    "fy_start": "2023-04-01",
    "fy_end": "2024-03-31",
    "sections": ["principle_6"]
  }'
```

**Generate sectional XBRL:**

```bash
curl -X POST http://localhost:8001/generate \
  -H "Content-Type: application/json" \
  -d '{
    "entity_cin": "L24100MH1965PLC013089",
    "fy_start": "2023-04-01",
    "fy_end": "2024-03-31",
    "sections": ["environmental"],
    "output_filename": "environmental_report.xml"
  }'
```

### Python API Usage

```python
from sectional_generator import SectionalXBRLGenerator, SectionalValidator
from section_config import SectionType

# Initialize generator
generator = SectionalXBRLGenerator()

# Generate environmental section
success, output_path, validation = generator.generate(
    entity_cin="L24100MH1965PLC013089",
    fy_start="2023-04-01",
    fy_end="2024-03-31",
    sections=[SectionType.PRINCIPLE_6],
    output_filename="env_report.xml"
)

if success:
    print(f"Generated: {output_path}")
else:
    print(f"Error: {output_path}")

# Check validation results
if validation and validation.warnings:
    print("Warnings:")
    for w in validation.warnings:
        print(f"  [{w.code}] {w.message}")
```

## Output Structure

Generated files are saved to `sectional_generator/output/`:

```
output/
├── sectional_principle_6_20240115_143022.xml
├── sectional_esg_20240115_144530.xml
├── sectional_validation_report.md
└── ...
```

## Validation

Validation runs automatically before generation (unless `--skip-validation` is used).

### Validation Checks

| Code     | Severity | Description                       |
| -------- | -------- | --------------------------------- |
| SECT_001 | Error    | No data found for entity/FY       |
| SECT_002 | Error    | No facts match requested sections |
| SECT_003 | Warning  | Empty or NULL values found        |
| SECT_004 | Warning  | Duplicate facts detected          |
| SECT_005 | Warning  | No context ordering found         |

### Validation Report

A detailed validation report is exported to `output/sectional_validation_report.md` containing:

- Validation status (PASSED/FAILED)
- Statistics (total facts, matching facts, etc.)
- All errors with details
- All warnings with tag/context info
- Informational messages

## Project Structure

```
sectional_generator/
├── __init__.py
├── section_config.py      # Section definitions and patterns
├── sectional_generator.py # Core generator with validation
├── api.py                 # FastAPI REST API
├── README.md              # This file
└── output/                # Generated files
```

## Integration with Main Project

This mini-project uses the same database as the main XBRL generator:

- **Database:** `XBRL_XML` (PostgreSQL)
- **Tables Used:**
  - `brsr_data` - Fact data
  - `context_ordering` - Context definitions
  - `unit_definitions` - Unit definitions
  - `file_metadata` - XML metadata

## Adding New Sections

To add a new section pattern, edit `section_config.py`:

```python
# In SECTION_DEFINITIONS dict
SectionType.NEW_SECTION: SectionDefinition(
    section_type=SectionType.NEW_SECTION,
    name="New Section Name",
    description="Description of the section",
    tag_patterns=[
        "TagPattern1",
        "TagPattern2",
        # Add patterns that match tags in this section
    ],
    required_contexts=["CurrentYear", "PreviousYear"],
),
```

## Troubleshooting

### No facts found

- Check if the CIN and FY dates are correct
- Verify data exists in `brsr_data` table
- Check tag patterns match your data

### Validation fails

- Review `output/sectional_validation_report.md`
- Fix errors in source data
- Use `--skip-validation` only for debugging

### XML not well-formed

- Check context_ordering has valid XML
- Verify unit_definitions has valid XML
- Check for special characters in values

## License

Part of SEBI BRSR XBRL Engine project.
