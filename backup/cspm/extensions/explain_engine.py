import json

with open("data/remediation_explain.json") as f:
    EXPLAIN = json.load(f)

def get_explanation(check_id):
    return EXPLAIN.get(check_id)
