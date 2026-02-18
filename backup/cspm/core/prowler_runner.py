import os
from config import PROWLER_OUTPUT_DIR

def run_prowler():
    os.makedirs(PROWLER_OUTPUT_DIR, exist_ok=True)
    cmd = f"prowler aws --services s3 -M csv -o {PROWLER_OUTPUT_DIR}"
    os.system(cmd)
