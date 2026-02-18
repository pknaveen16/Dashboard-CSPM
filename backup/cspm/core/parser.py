import csv

def parse_prowler_csv(csv_path):
    findings = []

    with open(csv_path, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=";")

        print("[DEBUG] CSV Columns:", reader.fieldnames)

        for row in reader:
            status = row.get("STATUS", "").strip().upper()
            severity = row.get("SEVERITY", "").strip().upper()

            if status == "FAIL":
                finding = {
                    "check_id": row.get("CHECK_ID", "unknown"),
                    "resource": row.get("RESOURCE_NAME", "unknown"),
                    "severity": severity,
                    "status": status
                }
                findings.append(finding)

    print(f"[DEBUG] Parsed FAIL findings: {len(findings)}")
    return findings
