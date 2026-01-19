-- ============================================================================
-- XBRL-to-XML-SEBI Database Setup Script
-- ============================================================================
-- This script sets up the complete PostgreSQL database for the BRSR XBRL Engine.
-- Run this script as a PostgreSQL superuser (e.g., postgres).
--
-- Usage:
--   psql -U postgres -f postgres.sql
--
-- Or step by step:
--   1. psql -U postgres
--   2. \i postgres.sql
-- ============================================================================

-- ============================================================================
-- STEP 1: Create Database and User
-- ============================================================================

-- Create the user (change password as needed)
DO $$
BEGIN
    IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'developer') THEN
        CREATE ROLE developer WITH LOGIN PASSWORD 'sriyanshuazad';
    END IF;
END
$$;

-- Allow user to create databases (needed for some operations)
ALTER ROLE developer CREATEDB;

-- Create the database if it doesn't exist
-- Note: You may need to run this separately if database doesn't exist
-- CREATE DATABASE "XBRL_XML" OWNER developer;

-- Connect to the database (run manually if needed)
-- \c XBRL_XML

-- ============================================================================
-- STEP 2: Drop Existing Tables (Clean Slate)
-- ============================================================================

DROP TABLE IF EXISTS brsr_data CASCADE;
DROP TABLE IF EXISTS taxonomy_map CASCADE;
DROP TABLE IF EXISTS brsr_contexts CASCADE;
DROP TABLE IF EXISTS context_ordering CASCADE;
DROP TABLE IF EXISTS file_metadata CASCADE;
DROP TABLE IF EXISTS unit_definitions CASCADE;

-- ============================================================================
-- STEP 3: Create Tables
-- ============================================================================

-- -----------------------------------------------------------------------------
-- Table: taxonomy_map
-- Purpose: Stores the BRSR taxonomy dictionary (tag definitions)
-- This table must be populated first (via schema_loader.py)
-- -----------------------------------------------------------------------------
CREATE TABLE taxonomy_map (
    tag_name VARCHAR(255) PRIMARY KEY,      -- e.g., "in-capmkt:Turnover"
    data_type VARCHAR(255),                 -- e.g., "xbrli:monetaryItemType"
    period_type VARCHAR(100),               -- e.g., "duration" or "instant"
    required_axis VARCHAR(255)              -- e.g., "in-capmkt:DirectorAxis"
);

COMMENT ON TABLE taxonomy_map IS 'BRSR Taxonomy dictionary - maps tag names to their data types';
COMMENT ON COLUMN taxonomy_map.tag_name IS 'Fully qualified tag name with in-capmkt prefix';
COMMENT ON COLUMN taxonomy_map.data_type IS 'XBRL data type (e.g., xbrli:monetaryItemType)';
COMMENT ON COLUMN taxonomy_map.period_type IS 'Period type: duration or instant';

-- -----------------------------------------------------------------------------
-- Table: brsr_data
-- Purpose: Stores the actual BRSR fact data (values)
-- -----------------------------------------------------------------------------
CREATE TABLE brsr_data (
    id SERIAL PRIMARY KEY,
    entity_cin VARCHAR(25),                 -- Corporate Identity Number
    fy_start DATE,                          -- Financial year start
    fy_end DATE,                            -- Financial year end
    tag_name VARCHAR(255) REFERENCES taxonomy_map(tag_name),
    value TEXT,                             -- The actual value
    unit VARCHAR(50),                       -- Unit reference (e.g., INR, pure)
    dimensions JSONB DEFAULT '{}'::jsonb,   -- Dimensional qualifiers
    context_id VARCHAR(255),                -- Original XBRL context ID
    fact_order INTEGER,                     -- Order of fact in original document
    decimals TEXT                           -- Decimals attribute for numeric values
);

COMMENT ON TABLE brsr_data IS 'BRSR fact data - stores actual reported values';
COMMENT ON COLUMN brsr_data.entity_cin IS 'Corporate Identity Number of the reporting entity';
COMMENT ON COLUMN brsr_data.context_id IS 'Original XBRL context ID for bit-perfect regeneration';
COMMENT ON COLUMN brsr_data.fact_order IS 'Original order of fact for bit-perfect regeneration';
COMMENT ON COLUMN brsr_data.decimals IS 'Decimals attribute for numeric precision';

-- Ensure unique facts (no duplicates for same entity/period/tag/dimensions)
ALTER TABLE brsr_data 
ADD CONSTRAINT unique_fact_constraint 
UNIQUE (entity_cin, fy_end, tag_name, dimensions);

-- Index for common queries
CREATE INDEX idx_brsr_data_entity ON brsr_data(entity_cin);
CREATE INDEX idx_brsr_data_period ON brsr_data(fy_end);
CREATE INDEX idx_brsr_data_tag ON brsr_data(tag_name);

-- -----------------------------------------------------------------------------
-- Table: brsr_contexts
-- Purpose: Stores parsed XBRL contexts (legacy, for reference)
-- -----------------------------------------------------------------------------
CREATE TABLE brsr_contexts (
    id SERIAL PRIMARY KEY,
    context_key VARCHAR(255) UNIQUE NOT NULL,
    entity_cin VARCHAR(25),
    period_start DATE,
    period_end DATE,
    dimensions JSONB
);

COMMENT ON TABLE brsr_contexts IS 'Parsed XBRL contexts (legacy support)';

-- -----------------------------------------------------------------------------
-- Table: context_ordering
-- Purpose: Stores context order and raw XML for bit-perfect regeneration
-- -----------------------------------------------------------------------------
CREATE TABLE context_ordering (
    id SERIAL PRIMARY KEY,
    context_id VARCHAR(255) UNIQUE NOT NULL,  -- Original context ID
    sort_order INTEGER NOT NULL,              -- Order in original document
    context_xml TEXT                          -- Raw XML for bit-perfect output
);

COMMENT ON TABLE context_ordering IS 'Context ordering for bit-perfect XML regeneration';
COMMENT ON COLUMN context_ordering.context_xml IS 'Raw context XML preserved from original file';

-- -----------------------------------------------------------------------------
-- Table: file_metadata
-- Purpose: Stores file-level metadata for bit-perfect regeneration
-- -----------------------------------------------------------------------------
CREATE TABLE file_metadata (
    id SERIAL PRIMARY KEY,
    xml_declaration TEXT,                     -- Original XML declaration
    namespace_map TEXT,                       -- JSON map of namespace prefixes to URIs
    schema_ref TEXT,                          -- Schema reference path
    line_ending TEXT DEFAULT 'LF',            -- Line ending style (LF or CRLF)
    raw_schema_ref TEXT,                      -- Raw schemaRef element XML
    unit_decimals_order TEXT DEFAULT 'unitRef_first',  -- Order of unitRef/decimals attrs
    has_trailing_newline BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

COMMENT ON TABLE file_metadata IS 'File-level metadata for bit-perfect XML regeneration';
COMMENT ON COLUMN file_metadata.namespace_map IS 'JSON object mapping namespace prefixes to URIs';
COMMENT ON COLUMN file_metadata.line_ending IS 'Line ending: LF (Unix) or CRLF (Windows)';

-- -----------------------------------------------------------------------------
-- Table: unit_definitions
-- Purpose: Stores unit definitions and their XML for bit-perfect regeneration
-- -----------------------------------------------------------------------------
CREATE TABLE unit_definitions (
    id SERIAL PRIMARY KEY,
    unit_id TEXT UNIQUE NOT NULL,             -- Unit ID (e.g., INR, pure, Gigajoule)
    unit_xml TEXT NOT NULL,                   -- Raw unit XML
    sort_order INTEGER NOT NULL               -- Order in original document
);

COMMENT ON TABLE unit_definitions IS 'XBRL unit definitions for bit-perfect regeneration';

-- ============================================================================
-- STEP 4: Set Permissions
-- ============================================================================

-- Grant all privileges on tables to developer
GRANT ALL PRIVILEGES ON TABLE taxonomy_map TO developer;
GRANT ALL PRIVILEGES ON TABLE brsr_data TO developer;
GRANT ALL PRIVILEGES ON TABLE brsr_contexts TO developer;
GRANT ALL PRIVILEGES ON TABLE context_ordering TO developer;
GRANT ALL PRIVILEGES ON TABLE file_metadata TO developer;
GRANT ALL PRIVILEGES ON TABLE unit_definitions TO developer;

-- Grant usage on sequences (required for auto-increment IDs)
GRANT USAGE, SELECT ON SEQUENCE brsr_data_id_seq TO developer;
GRANT USAGE, SELECT ON SEQUENCE brsr_contexts_id_seq TO developer;
GRANT USAGE, SELECT ON SEQUENCE context_ordering_id_seq TO developer;
GRANT USAGE, SELECT ON SEQUENCE file_metadata_id_seq TO developer;
GRANT USAGE, SELECT ON SEQUENCE unit_definitions_id_seq TO developer;

-- Set ownership
ALTER TABLE taxonomy_map OWNER TO developer;
ALTER TABLE brsr_data OWNER TO developer;
ALTER TABLE brsr_contexts OWNER TO developer;
ALTER TABLE context_ordering OWNER TO developer;
ALTER TABLE file_metadata OWNER TO developer;
ALTER TABLE unit_definitions OWNER TO developer;

-- ============================================================================
-- STEP 5: Verification
-- ============================================================================

-- Show created tables
SELECT table_name, table_type 
FROM information_schema.tables 
WHERE table_schema = 'public' 
ORDER BY table_name;

-- ============================================================================
-- POST-SETUP INSTRUCTIONS
-- ============================================================================
/*
After running this SQL script, complete the setup:

1. Load the BRSR Taxonomy (required before importing any XML):
   
   python schema_loader.py

   This reads the taxonomy XSD files and populates the taxonomy_map table
   with ~1000+ valid BRSR tag definitions.

2. Import an XML file:
   
   # Edit xml_importer.py to set INPUT_XML_PATH to your file
   python xml_importer.py

3. Generate XML output:
   
   python main_bitperfect.py

4. Run API server:
   
   python -m uvicorn api:app --port 8000

5. Test bit-perfect regeneration:
   
   python test_all_xml.py

DATABASE CONNECTION SETTINGS:
-----------------------------
Update these in your Python files if needed:

DB_CONFIG = {
    "dbname": "XBRL_XML",
    "user": "developer", 
    "password": "sriyanshuazad",  -- Change this!
    "host": "localhost"
}

Files that use DB_CONFIG:
- xml_importer.py
- main_bitperfect.py
- schema_loader.py
- api.py
- validation_engine.py

*/
