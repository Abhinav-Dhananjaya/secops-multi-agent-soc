from src.agent import triage_log

def test_triage_log_high_risk():
    log = "CRITICAL: unauthorized root_login_fail detected from IP 192.168.1.50"
    assert triage_log(log) == "HIGH_RISK"

def test_triage_log_normal():
    log = "INFO: User login successful"
    assert triage_log(log) == "NORMAL"

def test_triage_log_empty():
    assert triage_log("") == "LOW"
