import psycopg2
from config import DB_CONFIG

def get_conn():
    return psycopg2.connect(**DB_CONFIG)

def insert_findings(findings):
    conn = get_conn()
    cur = conn.cursor()

    for f in findings:
        cur.execute(
            "INSERT INTO findings (check_id, resource, severity, status) VALUES (%s,%s,%s,%s)",
            (f["check_id"], f["resource"], f["severity"], f["status"])
        )

    conn.commit()
    cur.close()
    conn.close()

def save_snapshot(findings, risk_score):
    from datetime import datetime
    conn = get_conn()
    cur = conn.cursor()

    now = datetime.now()

    # Save risk snapshot
    cur.execute(
        "INSERT INTO risk_snapshots (scan_time, risk_score) VALUES (%s, %s)",
        (now, risk_score)
    )

    # Save findings snapshot
    for f in findings:
        cur.execute(
            "INSERT INTO finding_history (check_id, resource, status, scan_time) VALUES (%s,%s,%s,%s)",
            (f["check_id"], f["resource"], f["status"], now)
        )

    conn.commit()
    cur.close()
    conn.close()

def get_last_two_snapshots():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        SELECT scan_time, risk_score
        FROM risk_snapshots
        ORDER BY scan_time DESC
        LIMIT 2
    """)

    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows
