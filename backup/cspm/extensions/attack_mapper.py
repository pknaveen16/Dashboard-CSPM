import json

with open("data/attack_map.json") as f:
    ATTACK_MAP = json.load(f)

def get_attack_info(check_id):
    return ATTACK_MAP.get(check_id)
