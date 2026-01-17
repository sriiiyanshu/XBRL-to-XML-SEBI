# BRSR XBRL Engine - Quick Start Guide

## Prerequisites

- Python 3.8+
- PostgreSQL
- Git

---

## Step 1: Clone & Install

```bash
git clone <repository-url>
cd XBRL-to-XML-SEBI
pip install -r requirements.txt
```

---

## Step 2: Database Setup

```bash
# Create database
createdb XBRL_XML

# Import schema
psql -U developer -d XBRL_XML -f postgres.sql

# Update credentials in code if needed:
# user='developer', password='sriyanshuazad', host='localhost'
```

---

## Step 3: Load Your Data

Insert BRSR data into `brsr_data` table with your company's CIN.

Example:

```sql
INSERT INTO brsr_data (entity_cin, tag_name, tag_value, context_id, fy_start, fy_end)
VALUES ('L12345MH2000PLC123456', 'CINOfCompany', 'L12345MH2000PLC123456', 'ctx_duration', '2023-04-01', '2024-03-31');
```

---

## Step 4: Generate XML

### Option A: Full BRSR Report

```bash
python main.py --cin L12345MH2000PLC123456 --output output.xml
```

### Option B: Sectional Report

```bash
# Section A only
python sectional_generator/sectional_generator.py --cin L12345MH2000PLC123456 --sections section_a --output section_a.xml

# Multiple sections
python sectional_generator/sectional_generator.py --cin L12345MH2000PLC123456 --sections section_a principle_6 --output partial.xml

# ESG report
python sectional_generator/sectional_generator.py --cin L12345MH2000PLC123456 --sections esg --output esg.xml
```

### Option C: API

```bash
# Start API server
uvicorn api:app --reload

# Call API
curl -X POST http://localhost:8000/api/generate-xml \
  -H "Content-Type: application/json" \
  -d @templates/api_request_template.json
```

---

## Step 5: Validate Output

```bash
python validator.py --input output.xml
```

Check `validation_report.json` and `validation_report.md` for results.

---

## Available Sections

| Section Code  | Description                      |
| ------------- | -------------------------------- |
| `section_a`   | General Disclosure (542 tags)    |
| `section_b`   | Management & Process (33 tags)   |
| `principle_1` | Ethics & Transparency (48 tags)  |
| `principle_2` | Product Responsibility (44 tags) |
| `principle_3` | Employee Wellbeing (168 tags)    |
| `principle_4` | Stakeholder Engagement (12 tags) |
| `principle_5` | Human Rights (61 tags)           |
| `principle_6` | Environmental (95 tags)          |
| `principle_7` | Public Policy (16 tags)          |
| `principle_8` | Inclusive Growth (38 tags)       |
| `principle_9` | Customer Value (16 tags)         |
| `esg`         | Combined E+S+G (P1,P3,P5,P6,P8)  |
| `full`        | Complete BRSR (1073 tags)        |

---

## Tag Reference

See `templates/BRSR_TAGS_LIST.csv` for complete tag list with data types.

---

## Common Issues

**Database connection failed:**

- Check PostgreSQL is running: `pg_isready`
- Verify credentials in code

**No data found:**

- Check CIN matches exactly in `brsr_data` table
- Verify `fy_start` and `fy_end` dates

**Validation errors:**

- Check `validation_report.md` for specific issues
- Ensure all required tags have values

---

## File Structure

```
main.py                     # Full BRSR generator
sectional_generator/        # Sectional generator
  sectional_generator.py    # CLI tool
  api.py                    # FastAPI endpoints
validator.py                # Validation engine
templates/                  # JSON templates & tag reference
  api_request_template.json # API input format
  BRSR_TAGS_LIST.csv       # Complete tag list
```

---

## Next Steps

1. Review `templates/README.md` for detailed API documentation
2. Check `templates/BRSR_TAG_REFERENCE.md` for tag descriptions
3. Use `templates/api_request_template.json` as API input template
