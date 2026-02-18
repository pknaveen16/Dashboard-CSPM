WEIGHTS = {
    "CRITICAL": 10,
    "HIGH": 7,
    "MEDIUM": 4,
    "LOW": 1
}

def compute_risk(findings):
    score = 0

    for f in findings:
        status = f.get("status", "").strip().upper()
        severity = f.get("severity", "").strip().upper()

        if status == "FAIL":
            score += WEIGHTS.get(severity, 1)

    return score
