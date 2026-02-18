def is_drift(prev_status, current_status):
    return prev_status == "PASS" and current_status == "FAIL"
