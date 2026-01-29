# SEBI BRSR XBRL Engine (Bit-Perfect XML Generator)

Generate SEBI-compliant BRSR XBRL instance documents **without Excel**. This engine loads the official taxonomy, validates data before and after generation, and produces XML that matches the SEBI Excel utility output byte-for-byte.

## What this project does

- Imports XBRL files into PostgreSQL for structured storage.
- Loads SEBI taxonomy definitions into a tag dictionary.
- Runs **pre-validation** (type, required fields, calculations, dimensions).
- Generates **bit-perfect** XBRL output from the database.
- Runs **post-validation** (schema + well‑formedness).
- Exposes a FastAPI interface to generate XBRL directly from JSON.

## Why this instead of Excel (scale vs. spreadsheet)

Excel utilities are great for single-company, manual submissions, but they are not designed for high‑volume or automated pipelines. This engine enables:

- **Automation:** API- or batch-driven generation, suitable for scheduled or CI/CD workflows.
- **Consistency:** Validation gates prevent bad filings from being generated.
- **Auditability:** Data stored in PostgreSQL with deterministic output.
- **Speed:** Avoids manual Excel macros and repeated copy/paste across entities.
- **Scalability:** Run multiple companies/periods as separate DB jobs or API requests.

## How it works (pipeline)

1. **Load taxonomy** into the database (tag dictionary).
2. **Import data** from an existing XBRL file or via JSON API.
3. **Pre-validate** data against taxonomy rules.
4. **Generate** XBRL instance (bit‑perfect XML).
5. **Post-validate** XML against schema.

## Quick start

### Prerequisites

- Python 3.10+
- PostgreSQL 12+
- SEBI taxonomy files (download from NSE and unzip into `Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/`)

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create database schema

```bash
createdb XBRL_XML
psql -d XBRL_XML -f postgres.sql
```

### Configure database credentials

Update `DB_CONFIG` in these files to match your environment:

- `schema_loader.py`
- `xml_importer.py`
- `main_bitperfect.py`
- `validation_engine.py`
- `api.py`

### Load taxonomy

```bash
python schema_loader.py
```

### Import an existing XBRL file (optional but recommended)

Set `INPUT_XML_PATH` in `xml_importer.py`, then run:

```bash
python xml_importer.py
```

### Generate XML

```bash
python main_bitperfect.py
# Use --skip-validation only for debugging
# python main_bitperfect.py --skip-validation
```

Outputs:

- `output.xml`
- `output_pretty.xml`

### Run the API (optional)

```bash
uvicorn api:app --reload
```

Direct JSON generation endpoint:

- `POST /api/generate-xml`

Use templates in `templates/` such as:

- `api_request_schema.json`
- `api_full_template.json`

## Scaling usage

For high-volume BRSR generation, use one of the following patterns:

- **Batch jobs:** Load multiple entities into the database and run `main_bitperfect.py` per entity/period.
- **API-driven:** Send JSON payloads via `/api/generate-xml` from your backend or ETL pipeline.
- **Parallel processing:** Run multiple isolated databases or schema namespaces to avoid lock contention.
- **Audit & compliance:** Store both input facts and generated XML for traceability.

This removes Excel from the critical path and makes reporting suitable for multi‑entity, multi‑period operations.

## Project map

- `schema_loader.py` — Load taxonomy tags into DB
- `xml_importer.py` — Import XBRL into DB (preserves order)
- `validation_engine.py` — Pre & post validation
- `main_bitperfect.py` — Bit‑perfect XML generator
- `api.py` — FastAPI endpoints for generation & validation
- `postgres.sql` — Database schema
- `Taxonomy_BUSINESS_RESPONSIBILITY_SUSTAINABILITY_REPORTING/` — Taxonomy files
- `templates/` — JSON request templates and tag lists

## Documentation

- `docs/README.md` — Full technical documentation
- `docs/QUICKSTART.md` — Detailed setup guide

---

If you need help integrating this into a larger workflow (queues, job runners, multi-tenant DBs), open an issue with your target scale and deployment environment.
