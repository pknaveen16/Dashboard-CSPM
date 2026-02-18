CREATE TABLE IF NOT EXISTS findings (
    id SERIAL PRIMARY KEY,
    check_id TEXT,
    resource TEXT,
    severity TEXT,
    status TEXT
);

CREATE TABLE IF NOT EXISTS remediation_logs (
    id SERIAL PRIMARY KEY,
    check_id TEXT,
    action TEXT,
    result TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
