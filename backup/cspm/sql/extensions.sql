CREATE TABLE IF NOT EXISTS remediation_policy (
    check_id TEXT PRIMARY KEY,
    mode TEXT DEFAULT 'AUTO'
);

CREATE TABLE IF NOT EXISTS risk_snapshots (
    scan_time TIMESTAMP,
    risk_score INT
);

CREATE TABLE IF NOT EXISTS finding_history (
    check_id TEXT,
    resource TEXT,
    status TEXT,
    scan_time TIMESTAMP
);
