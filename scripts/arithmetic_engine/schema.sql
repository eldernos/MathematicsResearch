-- Original search tables (schema 1).
CREATE TABLE IF NOT EXISTS jobs (
    id TEXT PRIMARY KEY,
    config TEXT NOT NULL,
    source TEXT NOT NULL,
    priority INTEGER NOT NULL,
    total INTEGER NOT NULL CHECK (total > 0),
    cursor INTEGER NOT NULL DEFAULT 0 CHECK (cursor >= 0 AND cursor <= total),
    stats TEXT NOT NULL DEFAULT '{}',
    status TEXT NOT NULL DEFAULT 'queued'
        CHECK (status IN ('queued', 'incomplete_search', 'complete')),
    detail TEXT
);
CREATE TABLE IF NOT EXISTS candidates (
    id TEXT PRIMARY KEY,
    adapter TEXT NOT NULL,
    certificate TEXT NOT NULL,
    quality INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS job_candidates (
    job TEXT NOT NULL REFERENCES jobs(id),
    candidate TEXT NOT NULL REFERENCES candidates(id),
    label TEXT,
    PRIMARY KEY (job, candidate)
);
CREATE TABLE IF NOT EXISTS frontier (
    scope TEXT NOT NULL,
    candidate TEXT NOT NULL REFERENCES candidates(id),
    profile TEXT NOT NULL,
    PRIMARY KEY (scope, candidate)
);
