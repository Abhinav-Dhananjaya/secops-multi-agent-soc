def triage_log(log_line: str) -> str:
    """Analyzes a security log line and flags high-risk anomalies."""
    if not log_line:
        return "LOW"
    
    critical_keywords = ["unauthorized", "root_login_fail", "sql_injection", "malware"]
    if any(keyword in log_line.lower() for keyword in critical_keywords):
        return "HIGH_RISK"
    
    return "NORMAL"
