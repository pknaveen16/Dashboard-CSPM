from core.db import get_conn

def can_remediate(check_id):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT mode FROM remediation_policy WHERE check_id=%s", (check_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()

    if not row:
        return True  # default AUTO

    mode = row[0]
    if mode == "AUTO":
        return True
    return False
