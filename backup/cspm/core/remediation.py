import subprocess
import os

ANSIBLE_DIR = os.path.join(os.getcwd(), "ansible")

PLAYBOOK_MAP = {
    "s3_bucket_public_access": "s3_fix.yml",
    "s3_bucket_policy_public_write_access": "s3_fix.yml",
    "s3_bucket_public_write_acl": "s3_fix.yml",
}

def remediate(findings):
    print("\n========== STARTING AUTO-REMEDIATION ==========\n")

    for f in findings:
        check = f["check_id"]

        if check in PLAYBOOK_MAP:
            playbook = PLAYBOOK_MAP[check]
            playbook_path = os.path.join(ANSIBLE_DIR, playbook)

            print(f"[+] Remediating {check} using {playbook_path}")

            cmd = ["ansible-playbook", playbook_path]
            subprocess.run(cmd)
        else:
            print(f"[-] No playbook mapped for {check}")
