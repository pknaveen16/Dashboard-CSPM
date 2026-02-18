from flask import Flask, jsonify
import glob
import os
import time

from core.prowler_runner import run_prowler
from core.parser import parse_prowler_csv
from core.db import insert_findings
from core.remediation import remediate
from core.rescan import run_rescan

app = Flask(__name__)

@app.route("/scan")
def scan():
    print("\n========== STARTING CSPM SCAN ==========\n")

    # 1. Run prowler
    run_prowler()

    # 2. Get latest CSV
    csv_files = glob.glob("scans/last/*.csv")
    if not csv_files:
        return jsonify({"error": "No scan results found"}), 500

    csv_files.sort(reverse=True)
    csv_file = csv_files[0]

    print(f"[INFO] Using CSV: {csv_file}")

    # 3. Parse FAIL findings
    findings = parse_prowler_csv(csv_file)

    print(f"[DEBUG] Total FAIL findings: {len(findings)}")

    # 4. Save to DB (optional)
    try:
        insert_findings(findings)
    except Exception as e:
        print("[WARN] DB insert failed:", e)

    # 5. Compute risk score
    risk_weights = {
        "CRITICAL": 10,
        "HIGH": 7,
        "MEDIUM": 4,
        "LOW": 1
    }

    risk_score = 0
    for f in findings:
        sev = f.get("severity", "LOW").upper()
        risk_score += risk_weights.get(sev, 1)

    print(f"[DEBUG] Computed risk score: {risk_score}")

    # 6. Run auto-remediation
    remediate(findings)

    # 7. Verification rescan
    print("\n========== STARTING VERIFICATION RE-SCAN ==========\n")
    run_rescan()

    print("\n========== SCAN CYCLE COMPLETE ==========\n")

    return jsonify({
        "message": "Scan completed",
        "csv_used": csv_file,
        "fail_findings": len(findings),
        "risk_score": risk_score
    })


if __name__ == "__main__":
    # Prevent Flask from spawning ghost processes
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
