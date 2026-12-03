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

-- Operational state (schema 3). Original checkpoint rows retain their legacy shape.
CREATE TABLE job_runtime (
    job TEXT PRIMARY KEY REFERENCES jobs(id),
    status TEXT NOT NULL DEFAULT 'queued' CHECK (status IN (
        'queued', 'running', 'paused', 'interrupted', 'resource_limited', 'completed',
        'domain_enumerated_unevaluated', 'stale'
    )),
    sub_offset TEXT NOT NULL DEFAULT '0',
    sub_visits INTEGER NOT NULL DEFAULT 0,
    stop_reason TEXT,
    detail TEXT,
    resources TEXT NOT NULL DEFAULT '{}',
    coordinator_pid INTEGER,
    coordinator_host TEXT,
    coordinator_run_id TEXT,
    coordinator_started_at TEXT,
    process_command TEXT,
    run_started_ns INTEGER,
    run_started_cursor INTEGER,
    last_heartbeat_at INTEGER,
    last_committed_at INTEGER,
    rate_samples TEXT NOT NULL DEFAULT '[]'
);
CREATE TABLE deferred_evaluations (
    job TEXT NOT NULL REFERENCES jobs(id),
    work_unit INTEGER NOT NULL,
    rank TEXT NOT NULL,
    outcome TEXT NOT NULL,
    PRIMARY KEY (job, work_unit, rank)
) WITHOUT ROWID;

-- Candidate receipts (schema 4).
CREATE TABLE incomplete_evaluations (
    job_id TEXT NOT NULL REFERENCES jobs(id),
    work_unit_index INTEGER NOT NULL,
    sub_rank TEXT,
    candidate_key TEXT NOT NULL,
    adapter TEXT NOT NULL,
    input_json TEXT NOT NULL,
    label TEXT,
    failure_reason TEXT NOT NULL,
    error_type TEXT NOT NULL,
    required_resource_json TEXT NOT NULL,
    recorded_at INTEGER NOT NULL,
    retry_status TEXT NOT NULL CHECK (retry_status IN ('pending', 'resolved', 'failed')),
    stats_key TEXT
);
CREATE UNIQUE INDEX incomplete_by_position ON incomplete_evaluations(job_id, work_unit_index, COALESCE(sub_rank, ''));
CREATE INDEX incomplete_by_status ON incomplete_evaluations(job_id, retry_status, work_unit_index);
