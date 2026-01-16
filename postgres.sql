-- 1. Wipe old data if it exists
DROP TABLE IF EXISTS brsr_data CASCADE;
DROP TABLE IF EXISTS taxonomy_map CASCADE;
DROP TABLE IF EXISTS brsr_contexts CASCADE;

-- 2. The Dictionary (Now using in-capmkt prefix)
CREATE TABLE taxonomy_map (
    tag_name VARCHAR(255) PRIMARY KEY, -- e.g., "in-capmkt:Turnover"
    data_type VARCHAR(255),
    period_type VARCHAR(100),
    required_axis VARCHAR(255)         -- e.g., "in-capmkt:DirectorAxis"
);

-- 3. The Contexts (Who/When/Where)
CREATE TABLE brsr_contexts (
    id SERIAL PRIMARY KEY,
    context_key VARCHAR(255) UNIQUE NOT NULL,
    entity_cin VARCHAR(25),
    period_start DATE,
    period_end DATE,
    dimensions JSONB
);

-- 4. The Data (Facts)
CREATE TABLE brsr_data (
    id SERIAL PRIMARY KEY,
    entity_cin VARCHAR(25),
    fy_start DATE,
    fy_end DATE,
    tag_name VARCHAR(255) REFERENCES taxonomy_map(tag_name),
    value TEXT,
    unit VARCHAR(50),
    dimensions JSONB DEFAULT '{}'::jsonb
);




-- This ensures you can never have duplicate rows for the same fact
ALTER TABLE brsr_data 
ADD CONSTRAINT unique_fact_constraint 
UNIQUE (entity_cin, fy_end, tag_name, dimensions);


-- 1. Allow the user to read/write the table
GRANT ALL PRIVILEGES ON TABLE brsr_data TO developer;

-- 2. CRITICAL: Allow the user to use the auto-increment ID
-- (If you don't do this, your INSERTs will fail next)
GRANT USAGE, SELECT ON SEQUENCE brsr_data_id_seq TO developer;

-- 3. Repeat for the other table if you have it
GRANT ALL PRIVILEGES ON TABLE taxonomy_map TO developer;


ALTER TABLE brsr_data OWNER TO sriyanshuazad;