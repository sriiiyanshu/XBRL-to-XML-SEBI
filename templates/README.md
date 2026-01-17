# BRSR XBRL Templates - Complete Guide

## 🚨 IMPORTANT: Understanding the Two Generators

This project has **TWO** XML generators. Understanding when to use each is critical:

| Feature      | Main Generator (`main.py`)      | Sectional Generator                 |
| ------------ | ------------------------------- | ----------------------------------- |
| **Purpose**  | Full BRSR XBRL document         | Specific sections only              |
| **Input**    | Database (PostgreSQL)           | Database (PostgreSQL)               |
| **Output**   | Complete XBRL with all sections | Partial XBRL with selected sections |
| **Use Case** | Final submission to SEBI        | Validation, review, partial exports |

---

## 📁 Template Files Overview

| File                         | Purpose                      | When to Use                          |
| ---------------------------- | ---------------------------- | ------------------------------------ |
| `api_request_template.json`  | **API input format**         | When calling the API to generate XML |
| `api_request_schema.json`    | JSON Schema for validation   | Validate your API request            |
| `brsr_input_template.json`   | Human-readable full template | Understanding all available fields   |
| `brsr_minimal_template.json` | Quick start template         | Testing with minimal data            |
| `brsr_tagwise_template.json` | Direct XBRL tag mapping      | When you know exact XBRL tag names   |

---

## 🎯 api_request_template.json - Main API Input

### Does it generate FULL or SECTIONAL XML?

**ANSWER: BOTH!** It depends on what you send:

```
┌─────────────────────────────────────────────────────────────────┐
│                    api_request_template.json                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  FULL XML:      Include facts for ALL sections (1073+ tags)     │
│                 → Generates complete BRSR document               │
│                                                                  │
│  SECTIONAL XML: Include facts for SPECIFIC sections only        │
│                 → Generates partial BRSR document                │
│                                                                  │
│  The "sections" field in options controls this!                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Structure Explained

```json
{
  "entity": {
    "cin": "L12345MH2000PLC123456", // Company CIN (required)
    "name": "Your Company Name" // Company name (required)
  },

  "reporting_period": {
    "start_date": "2023-04-01", // FY start (required)
    "end_date": "2024-03-31", // FY end (required)
    "instant_date": "2024-03-31" // Balance sheet date (required)
  },

  "facts": [
    // Array of XBRL facts
    {
      "tag": "CINOfCompany", // XBRL tag name (required)
      "value": "L12345MH2000PLC123456", // Value (required)
      "period": "duration" // "duration" or "instant" (required)
    }
  ],

  "options": {
    "sections": ["full"], // ⭐ KEY FIELD - see below
    "validate": true,
    "output_format": "xml"
  }
}
```

### The `sections` Field - Controls Full vs Sectional

| Value                        | What it Generates                                    |
| ---------------------------- | ---------------------------------------------------- |
| `["full"]`                   | Complete BRSR document (all sections)                |
| `["section_a"]`              | Section A: General Disclosure only                   |
| `["section_b"]`              | Section B: Management & Process only                 |
| `["principle_1"]`            | Principle 1: Ethics & Transparency only              |
| `["principle_2"]`            | Principle 2: Product Responsibility only             |
| `["principle_3"]`            | Principle 3: Employee Wellbeing only                 |
| `["principle_4"]`            | Principle 4: Stakeholder Engagement only             |
| `["principle_5"]`            | Principle 5: Human Rights only                       |
| `["principle_6"]`            | Principle 6: Environmental only                      |
| `["principle_7"]`            | Principle 7: Public Policy only                      |
| `["principle_8"]`            | Principle 8: Inclusive Growth only                   |
| `["principle_9"]`            | Principle 9: Customer Value only                     |
| `["esg"]`                    | Environment (P6), Social (P3,P5,P8), Governance (P1) |
| `["section_a", "section_b"]` | Multiple specific sections                           |

---

## 📝 Example: Generate FULL XML

```json
{
  "entity": {
    "cin": "L12345MH2000PLC123456",
    "name": "ABC Limited"
  },
  "reporting_period": {
    "start_date": "2023-04-01",
    "end_date": "2024-03-31",
    "instant_date": "2024-03-31"
  },
  "facts": [
    { "tag": "CINOfCompany", "value": "L12345MH2000PLC123456", "period": "duration" },
    { "tag": "NameOfCompany", "value": "ABC Limited", "period": "duration" },
    { "tag": "YearOfIncorporation", "value": "2000", "period": "duration" }
    // ... ALL 1073+ tags for complete BRSR ...
  ],
  "options": {
    "sections": ["full"],
    "validate": true
  }
}
```

---

## 📝 Example: Generate SECTIONAL XML (Section A only)

```json
{
  "entity": {
    "cin": "L12345MH2000PLC123456",
    "name": "ABC Limited"
  },
  "reporting_period": {
    "start_date": "2023-04-01",
    "end_date": "2024-03-31",
    "instant_date": "2024-03-31"
  },
  "facts": [
    { "tag": "CINOfCompany", "value": "L12345MH2000PLC123456", "period": "duration" },
    { "tag": "NameOfCompany", "value": "ABC Limited", "period": "duration" },
    { "tag": "YearOfIncorporation", "value": "2000", "period": "duration" },
    { "tag": "RegisteredOfficeAddress", "value": "123 Business Park", "period": "duration" }
    // ... only Section A tags (542 tags) ...
  ],
  "options": {
    "sections": ["section_a"],
    "validate": true
  }
}
```

---

## 📝 Example: Generate ESG Report (Principles 1, 3, 5, 6, 8)

```json
{
  "entity": {
    "cin": "L12345MH2000PLC123456",
    "name": "ABC Limited"
  },
  "reporting_period": {
    "start_date": "2023-04-01",
    "end_date": "2024-03-31",
    "instant_date": "2024-03-31"
  },
  "facts": [
    // Principle 1 - Governance tags
    { "tag": "PercentageOfTrainingAndAwarenessProgramsCoverage", "value": "95", "period": "duration" },

    // Principle 3 - Social (Employee) tags
    { "tag": "TotalPermanentEmployeesMale", "value": "500", "period": "instant" },

    // Principle 5 - Human Rights tags
    { "tag": "StatementByDirectorOnHumanRights", "value": "...", "period": "duration" },

    // Principle 6 - Environmental tags
    { "tag": "TotalEnergyConsumptionInJouleOrMultiples", "value": "1000000", "period": "duration" },

    // Principle 8 - Inclusive Growth tags
    { "tag": "DetailsOfNegativeSocialImpactIdentified", "value": "...", "period": "duration" }
  ],
  "options": {
    "sections": ["esg"],
    "validate": true
  }
}
```

---

## 🔧 API Endpoints

### Main Generator API (Full XBRL)

```bash
POST /api/generate-xml
Content-Type: application/json

# Request body: api_request_template.json with sections: ["full"]
```

### Sectional Generator API

```bash
POST /api/sectional/generate
Content-Type: application/json

{
  "cin": "L12345MH2000PLC123456",
  "sections": ["section_a", "principle_6"],
  "fy_start": "2023-04-01",
  "fy_end": "2024-03-31"
}
```

---

## 🖥️ CLI Usage

### Full Generation (from database)

```bash
python main.py --cin L12345MH2000PLC123456 --output full_report.xml
```

### Sectional Generation (from database)

```bash
# Generate Section A only
python sectional_generator/sectional_generator.py \
  --cin L12345MH2000PLC123456 \
  --sections section_a \
  --output section_a.xml

# Generate multiple sections
python sectional_generator/sectional_generator.py \
  --cin L12345MH2000PLC123456 \
  --sections section_a section_b principle_6 \
  --output partial_report.xml

# Generate ESG report
python sectional_generator/sectional_generator.py \
  --cin L12345MH2000PLC123456 \
  --sections esg \
  --output esg_report.xml

# Generate full report via sectional generator
python sectional_generator/sectional_generator.py \
  --cin L12345MH2000PLC123456 \
  --sections full \
  --output full_report.xml
```

---

## 📊 Section Tag Counts

| Section     | Tag Count | Description                          |
| ----------- | --------- | ------------------------------------ |
| section_a   | 542       | General Disclosure                   |
| section_b   | 33        | Management and Process Disclosures   |
| principle_1 | 48        | Ethics, Transparency, Accountability |
| principle_2 | 44        | Product Lifecycle Sustainability     |
| principle_3 | 168       | Employee Wellbeing                   |
| principle_4 | 12        | Stakeholder Engagement               |
| principle_5 | 61        | Human Rights                         |
| principle_6 | 95        | Environmental                        |
| principle_7 | 16        | Public Policy                        |
| principle_8 | 38        | Inclusive Growth                     |
| principle_9 | 16        | Customer Value                       |
| **TOTAL**   | **1073**  | All BRSR tags                        |

---

## ❓ FAQ

### Q: Which template should I use for API calls?

**A:** Use `api_request_template.json`. It's the actual format the API expects.

### Q: Can api_request_template.json generate full XML?

**A:** Yes! Set `"sections": ["full"]` and include all facts.

### Q: Can api_request_template.json generate sectional XML?

**A:** Yes! Set `"sections": ["section_a"]` (or any section) and include only those section's facts.

### Q: What's the difference between the templates?

- `api_request_template.json` - What the API receives (machine format)
- `brsr_input_template.json` - Human-readable version with descriptions
- `brsr_minimal_template.json` - Quick test with minimal data
- `brsr_tagwise_template.json` - When you know exact XBRL tags

### Q: Where do I find all available XBRL tags?

**A:** See `sectional_generator/section_tag_mapping.json` for all 1073 tags organized by section.

### Q: What if I send facts for tags not in the requested section?

**A:** The sectional generator will filter them out. Only matching tags are included in output.

---

## 🔄 Workflow Summary

```
┌─────────────────────────────────────────────────────────────────┐
│                     BRSR XBRL Generation Flow                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. Client prepares JSON using api_request_template.json        │
│                           ↓                                      │
│  2. Sets "sections" field:                                       │
│     • ["full"] → Full BRSR document                             │
│     • ["section_a"] → Just Section A                            │
│     • ["esg"] → ESG-related principles                          │
│                           ↓                                      │
│  3. Sends to appropriate API endpoint                           │
│                           ↓                                      │
│  4. Generator filters facts by section tags                     │
│                           ↓                                      │
│  5. Generates valid XBRL XML                                    │
│                           ↓                                      │
│  6. Returns XML (full or sectional based on request)            │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📞 Support

For issues or questions about the templates:

1. Check `section_tag_mapping.json` for exact tag names
2. Validate your JSON against `api_request_schema.json`
3. Use `brsr_minimal_template.json` for quick testing
