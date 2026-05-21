-- ThreatWiki SQLite Schema

CREATE TABLE IF NOT EXISTS actors (
    id                    TEXT PRIMARY KEY,    -- group_id or "ETDA-{uuid[:8]}"
    stix_id               TEXT,
    uuid                  TEXT,
    primary_name          TEXT NOT NULL,
    aliases               TEXT,               -- JSON array
    country               TEXT,               -- JSON array
    country_source        TEXT,
    motivation            TEXT,               -- JSON array
    sponsor               TEXT,
    first_seen            TEXT,
    last_seen             TEXT,
    target_sectors        TEXT,               -- JSON array
    target_countries      TEXT,               -- JSON array
    sophistication        INTEGER,
    attribution_confidence TEXT,
    tags                  TEXT,               -- JSON array
    summary               TEXT,
    article_path          TEXT,
    sources_present       TEXT,               -- JSON array
    data_gaps             TEXT,               -- JSON array
    created_at            TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at            TIMESTAMP
);

CREATE TABLE IF NOT EXISTS techniques (
    id           TEXT PRIMARY KEY,            -- e.g. T1003
    name         TEXT,
    tactic       TEXT,
    description  TEXT,
    article_path TEXT,
    updated_at   TIMESTAMP
);

CREATE TABLE IF NOT EXISTS actor_techniques (
    actor_id         TEXT REFERENCES actors(id),
    technique_id     TEXT REFERENCES techniques(id),
    sub_technique_id TEXT,
    PRIMARY KEY (actor_id, technique_id)
);

CREATE TABLE IF NOT EXISTS software (
    id           TEXT PRIMARY KEY,            -- e.g. S0002 or tool name
    name         TEXT,
    type         TEXT,                        -- "tool" | "malware" | "etda-tool"
    description  TEXT,
    article_path TEXT
);

CREATE TABLE IF NOT EXISTS actor_software (
    actor_id    TEXT REFERENCES actors(id),
    software_id TEXT REFERENCES software(id),
    PRIMARY KEY (actor_id, software_id)
);

CREATE TABLE IF NOT EXISTS contradictions (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    actor_id    TEXT REFERENCES actors(id),
    field       TEXT,
    mitre_value TEXT,
    etda_value  TEXT,
    severity    TEXT,
    explanation TEXT,
    resolved    BOOLEAN DEFAULT FALSE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ingestion_log (
    id                   INTEGER PRIMARY KEY AUTOINCREMENT,
    actor_id             TEXT,
    action               TEXT,               -- created|updated|skipped|failed
    sources_used         TEXT,               -- JSON array
    model_used           TEXT,
    duration_seconds     REAL,
    techniques_count     INTEGER,
    contradictions_count INTEGER,
    created_at           TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Full-text search index
CREATE VIRTUAL TABLE IF NOT EXISTS actors_fts USING fts5(
    id, primary_name, aliases, summary, tags,
    content='actors', content_rowid='rowid'
);
