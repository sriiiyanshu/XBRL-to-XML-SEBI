# SEBI BRSR XBRL Engine

A **bit-perfect** XBRL generation engine for SEBI's Business Responsibility and Sustainability Reporting (BRSR) framework. This engine can import existing XBRL files and regenerate them with 100% byte-level accuracy.

## ✅ Current Status

### What's Working (Achieved)

| Feature                        | Status      | Description                                                                |
| ------------------------------ | ----------- | -------------------------------------------------------------------------- |
| **Bit-Perfect XML Generation** | ✅ Complete | Generates XBRL output identical to SEBI's Excel Utility output (MD5 match) |
| **Multi-File Support**         | ✅ Tested   | Verified with 3 different BRSR files with different configurations         |
| **Taxonomy Support**           | ✅ Complete | Supports both 2024-04-30 and 2025-05-31 taxonomy versions                  |
| **Database Storage**           | ✅ Complete | All facts, contexts, units stored in PostgreSQL                            |
| **Pre-Validation**             | ✅ Complete | Validates data types, calculations, dimensions BEFORE generation           |
| **Post-Validation**            | ✅ Complete | Validates XML well-formedness and XBRL schema AFTER generation             |
| **Validation Gate**            | ✅ Complete | Generation is BLOCKED if validation fails                                  |
| **Validation Reports**         | ✅ Complete | Exports detailed error/warning reports for frontend data refill            |
| **REST API**                   | ✅ Complete | FastAPI endpoints with validation integration                              |
| **Sectional Generator**        | ✅ Complete | Generate partial XBRL for specific sections (A/B/C, P1-P9)                 |

### Bit-Perfect Validation Results

| Test File               | MD5 Hash                           | File Size     | Status        |
| ----------------------- | ---------------------------------- | ------------- | ------------- |
| `golden_report_xml.xml` | `da36083e739c56f63aa1319b94a6c8de` | 575,418 bytes | ✅ 100% Match |
| `IGL-BRSR.xml`          | `78ee2ea6deda9b4a870f306eefbdacdb` | 833,562 bytes | ✅ 100% Match |
| `PCJ-BRSR.xml`          | `b8601ec887ad3cb905e3c78af687aecb` | 624,626 bytes | ✅ 100% Match |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        XBRL Engine Flow                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐    │
│  │ Excel/XBRL   │────▶│ xml_importer │────▶│  PostgreSQL  │    │
│  │    Input     │     │     .py      │     │   Database   │    │
│  └──────────────┘     └──────────────┘     └──────────────┘    │
│                                                   │             │
│                                                   ▼             │
│                       ┌──────────────────────────────────────┐  │
│                       │           Validation Layer           │  │
│                       ├──────────────────────────────────────┤  │
│                       │ • pre_validator.py (Types/Regex)     │  │
│                       │ • calc_validator.py (Math Rules)     │  │
│                       │ • validator.py (XBRL 2.1 Schema)     │  │
│                       └──────────────────────────────────────┘  │
│                                                   │             │
│                                                   ▼             │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐    │
│  │  output.xml  │◀────│main_bitperfect│◀────│   Database   │    │
│  │ (Bit-Perfect)│     │     .py      │     │    + Meta    │    │
│  └──────────────┘     └──────────────┘     └──────────────┘    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 File Structure

```
XBRL-to-XML-SEBI/
├── Core Engine
│   ├── xml_importer.py        # Imports XBRL → Database (preserves all metadata)
│   ├── main_bitperfect.py     # Generates bit-perfect XBRL with VALIDATION
│   └── main.py                # Original generator (superseded)
│
├── Validation (NEW - Integrated)
│   ├── validation_engine.py   # Comprehensive validation engine (PRE + POST)
│   ├── pre_validator.py       # Legacy pre-validation (standalone)
│   ├── calc_validator.py      # Legacy calculation validation (standalone)
│   └── validator.py           # Legacy XBRL schema validation (standalone)
│
├── Sectional Generator (Mini-Project)
│   └── sectional_generator/   # Generate partial XBRL by section
│       ├── section_config.py      # Section definitions (A/B/C, P1-P9)
│       ├── sectional_generator.py # Core generator with filtering
│       ├── api.py                 # REST API for sectional generation
│       └── README.md              # Sectional generator documentation
│
├── Loaders
│   ├── schema_loader.py       # Loads taxonomy schema into database
│   ├── relationship_loader.py # Loads XBRL relationships
│   └── context_factory.py     # Context ID generation utilities
│
├── API
│   └── api.py                 # FastAPI REST endpoints WITH VALIDATION
│
├── Database
│   └── postgres.sql           # PostgreSQL schema definition
│
├── Taxonomy
│   └── Taxonomy_BUSINESS.../  # SEBI BRSR Taxonomy files
│       ├── BRSR/              # Linkbases (cal, def, pre, ref)
│       └── core/              # Core schema files
│
└── Test Files
    ├── golden_report_xml.xml  # Reference file (2024 taxonomy)
    ├── IGL-BRSR.xml           # Test file (2025 taxonomy)
    └── PCJ-BRSR.xml           # Test file (2025 taxonomy)
```

---

## 🗄️ Database Schema

### Core Tables

```sql
-- Facts Storage
brsr_data (
    id SERIAL PRIMARY KEY,
    entity_cin VARCHAR(25),
    fy_start DATE,
    fy_end DATE,
    tag_name VARCHAR(255),
    value TEXT,
    unit VARCHAR(50),
    dimensions JSONB,
    context_id VARCHAR(100),    -- Original context ID
    fact_order INT,             -- Original ordering
    decimals VARCHAR(10)        -- Original decimals attribute
)

-- Taxonomy Dictionary
taxonomy_map (
    tag_name VARCHAR(255) PRIMARY KEY,
    data_type VARCHAR(255),
    period_type VARCHAR(100),
    required_axis VARCHAR(255)
)

-- Context Ordering (Bit-Perfect)
context_ordering (
    context_id VARCHAR(100) PRIMARY KEY,
    sort_order INT,
    context_xml TEXT           -- Raw XML for exact reproduction
)

-- Unit Definitions (Bit-Perfect)
unit_definitions (
    unit_id VARCHAR(50) PRIMARY KEY,
    unit_xml TEXT,             -- Raw XML for exact reproduction
    sort_order INT
)

-- File Metadata (Bit-Perfect)
file_metadata (
    id SERIAL PRIMARY KEY,
    xml_declaration TEXT,       -- e.g., <?xml version="1.0"?>
    namespace_map TEXT,         -- JSON of namespace prefixes
    schema_ref TEXT,            -- Schema reference filename
    line_ending VARCHAR(10),    -- 'CRLF' or 'LF'
    raw_schema_ref TEXT,        -- Raw schemaRef element
    unit_decimals_order TEXT,   -- 'unitRef_first' or 'decimals_first'
    has_trailing_newline BOOLEAN
)
```

---

## 🚀 Quick Start

### Prerequisites

1. **PostgreSQL** (v12+)
2. **Python 3.10+**
3. Required Python packages:
   ```bash
   pip install psycopg2-binary lxml fastapi uvicorn arelle-release
   ```

### Step 1: Setup Database

```bash
# Create database
createdb XBRL_XML

# Run schema
psql -d XBRL_XML -f postgres.sql

# Create additional tables for bit-perfect support
psql -d XBRL_XML -c "
CREATE TABLE IF NOT EXISTS context_ordering (
    context_id VARCHAR(100) PRIMARY KEY,
    sort_order INT NOT NULL,
    context_xml TEXT
);

CREATE TABLE IF NOT EXISTS unit_definitions (
    unit_id VARCHAR(50) PRIMARY KEY,
    unit_xml TEXT NOT NULL,
    sort_order INT NOT NULL
);

CREATE TABLE IF NOT EXISTS file_metadata (
    id SERIAL PRIMARY KEY,
    xml_declaration TEXT,
    namespace_map TEXT,
    schema_ref TEXT,
    line_ending VARCHAR(10),
    raw_schema_ref TEXT,
    unit_decimals_order TEXT DEFAULT 'unitRef_first',
    has_trailing_newline BOOLEAN DEFAULT TRUE
);

ALTER TABLE brsr_data ADD COLUMN IF NOT EXISTS context_id VARCHAR(100);
ALTER TABLE brsr_data ADD COLUMN IF NOT EXISTS fact_order INT;
ALTER TABLE brsr_data ADD COLUMN IF NOT EXISTS decimals VARCHAR(10);
"
```

### Step 2: Load Taxonomy (One-time)

```bash
python schema_loader.py
```

### Step 3: Import an Existing XBRL File

Edit `xml_importer.py` to set your input file:

```python
INPUT_XML_PATH = "your_file.xml"
```

Then run:

```bash
python xml_importer.py
```

### Step 4: Generate Bit-Perfect Output

```bash
python main_bitperfect.py
```

### Step 5: Verify Output

```bash
# Compare MD5 hashes
md5 your_file.xml output.xml

# Both should be identical!
```

---

## 🔍 Validation Flow

### Is the Engine Validating Before Generating?

**YES! Validation is now MANDATORY and INTEGRATED.**

The engine runs validation **BEFORE** and **AFTER** generation. Generation is **BLOCKED** if pre-validation fails.

```
┌─────────────────────────────────────────────────────────────────┐
│                    VALIDATED GENERATION FLOW                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐    │
│  │   Database   │────▶│ PRE-VALIDATE │────▶│  Pass/Fail?  │    │
│  │    Data      │     │              │     │              │    │
│  └──────────────┘     └──────────────┘     └──────────────┘    │
│                                                   │             │
│                              ┌────────────────────┴───┐         │
│                              │                        │         │
│                           PASS                      FAIL        │
│                              │                        │         │
│                              ▼                        ▼         │
│                       ┌──────────────┐        ┌──────────────┐  │
│                       │   GENERATE   │        │    BLOCK     │  │
│                       │   output.xml │        │  Generation  │  │
│                       └──────────────┘        └──────────────┘  │
│                              │                                  │
│                              ▼                                  │
│                       ┌──────────────┐                          │
│                       │POST-VALIDATE │                          │
│                       │ (XML Schema) │                          │
│                       └──────────────┘                          │
│                              │                                  │
│                              ▼                                  │
│                       ┌──────────────┐                          │
│                       │   SUCCESS    │                          │
│                       │  ✅ VALID    │                          │
│                       └──────────────┘                          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### Validation Layers

| Layer               | File                   | What It Validates                    | When                  |
| ------------------- | ---------------------- | ------------------------------------ | --------------------- |
| **PRE-VALIDATION**  | `validation_engine.py` |                                      | **BEFORE** Generation |
| └─ Data Types       |                        | Regex, enums, boolean, date, numeric |                       |
| └─ Calculations     |                        | Math relationships (totals = sum)    |                       |
| └─ Required Fields  |                        | CIN, fiscal year, minimum facts      |                       |
| └─ Dimensions       |                        | Required axis for dimensional tags   |                       |
| └─ Contexts         |                        | Context ID assignment                |                       |
| **POST-VALIDATION** | `validation_engine.py` |                                      | **AFTER** Generation  |
| └─ XML Well-formed  |                        | Valid XML syntax                     |                       |
| └─ XBRL Schema      |                        | XBRL 2.1 compliance (Arelle)         |                       |

### Running Validation

```bash
# Run validation only (without generating)
python validation_engine.py

# Generate with validation (DEFAULT - RECOMMENDED)
python main_bitperfect.py

# Generate WITHOUT validation (NOT RECOMMENDED)
python main_bitperfect.py --skip-validation
```

### Configuration

In `main_bitperfect.py`:

```python
SKIP_PRE_VALIDATION = False   # Set True to skip pre-validation
SKIP_POST_VALIDATION = False  # Set True to skip post-validation
STRICT_MODE = True            # If True, generation fails on ANY error
```

---

## 🌐 API Usage (Frontend Integration)

### Starting the API Server

```bash
python api.py
# Server runs on http://localhost:8000
# API docs at http://localhost:8000/docs (Swagger UI)
```

### API Endpoints

| Endpoint             | Method | Description                                |
| -------------------- | ------ | ------------------------------------------ |
| `/`                  | GET    | Health check with validation status        |
| `/validate`          | GET    | Run validation WITHOUT generating          |
| `/add-fact`          | POST   | Add/update a single fact (with validation) |
| `/generate-report`   | GET    | Generate XBRL with validation              |
| `/download-report`   | GET    | Download the generated XML file            |
| `/validation-status` | GET    | Check validation configuration             |

### Example: Validate Data First

```bash
# Check data quality before generating
curl http://localhost:8000/validate

# Response:
{
  "passed": true,
  "error_count": 0,
  "warning_count": 0,
  "errors": [],
  "warnings": []
}
```

### Example: Generate Report

```bash
# Generate with validation (DEFAULT)
curl http://localhost:8000/generate-report

# Response:
{
  "success": true,
  "message": "XBRL generated successfully with validation",
  "validation_passed": true,
  "file_size": 624626
}

# Download the generated file
curl http://localhost:8000/download-report -o report.xml
```

### Example: Add a Fact

```bash
curl -X POST http://localhost:8000/add-fact \
  -H "Content-Type: application/json" \
  -d '{
    "tag_name": "in-capmkt:Turnover",
    "value": "500000",
    "unit": "INR",
    "dimensions": {},
    "entity_cin": "L12345MH2025PLC000123",
    "fy_start": "2024-04-01",
    "fy_end": "2025-03-31"
  }'
```

### Validation in API

The API now validates:

1. **On Add** - Validates tag exists, required dimensions, data types
2. **On Generate** - Runs full pre/post validation pipeline
3. **Blocks** - Returns error if validation fails

---

## 🧩 Partial XML Generation (Section-wise)

### Can It Generate Partial XBRL for a Section?

**Current State: Not Yet Implemented**

The current engine generates the **complete XBRL file** with all facts in the database. However, the architecture supports section-wise generation with these modifications:

### Proposed Approach for Partial Generation

```python
# Conceptual - not yet implemented

def generate_partial_xbrl(section_filter):
    """
    Generate XBRL for a specific section only.

    Args:
        section_filter: Could be:
            - A list of tag prefixes: ["PrincipleOne", "PrincipleTwo"]
            - A dimension filter: {"in-capmkt:PrincipleAxis": "Principle1Member"}
            - A context filter: ["DCYMain", "ICYMain"]
    """
    # 1. Fetch only matching facts
    cur.execute("""
        SELECT * FROM brsr_data
        WHERE tag_name LIKE %s OR dimensions @> %s
        ORDER BY fact_order
    """, (f"%{section_filter}%", json.dumps(dimension_filter)))

    # 2. Generate XBRL with only those facts
    # (contexts and units would also be filtered to only include what's needed)
```

### BRSR Sections (For Reference)

| Section       | Prefix Pattern                     | Description                |
| ------------- | ---------------------------------- | -------------------------- |
| Section A     | `GeneralDisclosures*`              | General Disclosures        |
| Section B     | `ManagementAndProcessDisclosures*` | Management & Process       |
| Section C     | `PrincipleWisePerformance*`        | Principle-wise Performance |
| Principle 1-9 | `Principle{N}*`                    | Individual Principles      |

### Partial HTML Report

Once partial XBRL is generated, it can be transformed to HTML using an XSLT stylesheet or a custom renderer that reads the XBRL and generates the corresponding BRSR HTML sections.

---

## 🔮 Next Steps (Roadmap)

### Phase 1: Frontend Integration ✅ (Mostly Complete)

- [x] Update `api.py` to use `main_bitperfect.py`
- [x] Add validation endpoints (`/validate`)
- [x] Integrate validation into generation flow
- [ ] Add `context_id` and `fact_order` auto-generation for API-inserted facts
- [ ] Add bulk insert endpoint (`/add-facts-bulk`)

### Phase 2: Partial Generation

- [ ] Implement section-based filtering in generator
- [ ] Add `/generate-section` API endpoint
- [ ] Create HTML renderer for partial XBRL

### Phase 3: Excel Integration

- [ ] Direct Excel file parsing (bypass XBRL import)
- [ ] Map Excel cells to XBRL tags
- [ ] Support SEBI's official Excel utility format

### Phase 4: Production Hardening

- [x] Blocking validation (fail generation if validation fails)
- [x] Detailed error reporting
- [ ] Audit logging
- [ ] Multi-tenant support (multiple companies)

---

## 📊 Metadata Preserved for Bit-Perfect Output

The engine stores these metadata elements to achieve byte-level identical output:

| Metadata         | Table                                | Purpose                                         |
| ---------------- | ------------------------------------ | ----------------------------------------------- |
| XML Declaration  | `file_metadata.xml_declaration`      | `<?xml version="1.0" encoding="UTF-8"?>`        |
| Namespaces       | `file_metadata.namespace_map`        | Exact namespace order and URIs                  |
| Schema Reference | `file_metadata.raw_schema_ref`       | Attribute order in schemaRef element            |
| Line Endings     | `file_metadata.line_ending`          | CRLF (Windows) vs LF (Unix)                     |
| Trailing Newline | `file_metadata.has_trailing_newline` | Whether file ends with newline                  |
| Attribute Order  | `file_metadata.unit_decimals_order`  | `unitRef` vs `decimals` first                   |
| Context Order    | `context_ordering.sort_order`        | Original context sequence                       |
| Context XML      | `context_ordering.context_xml`       | Raw context element (preserves dimension order) |
| Unit Order       | `unit_definitions.sort_order`        | Original unit sequence                          |
| Unit XML         | `unit_definitions.unit_xml`          | Raw unit element                                |
| Fact Order       | `brsr_data.fact_order`               | Original fact sequence                          |
| Decimals         | `brsr_data.decimals`                 | Original decimals attribute value               |

---

## 🐛 Troubleshooting

### Common Issues

**1. MD5 Mismatch**

```bash
# Check file sizes first
wc -c original.xml output.xml

# Find first difference
cmp -l original.xml output.xml | head -5

# View bytes around difference
xxd original.xml | sed -n '1000,1010p'
```

**2. Database Connection Failed**

```bash
# Check PostgreSQL is running
pg_isready

# Verify credentials in DB_CONFIG
psql -U developer -d XBRL_XML -c "SELECT 1"
```

**3. Missing Taxonomy Files**

```bash
# Ensure taxonomy is extracted
unzip Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING.zip
```

---

## 📜 License

Internal Project - SEBI BRSR Compliance

---

## 👥 Contributors

- Lead Architect: Sriyanshu Azad
