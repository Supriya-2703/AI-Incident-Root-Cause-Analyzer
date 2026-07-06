def detect_severity(logs):

    logs = logs.upper()

    if "CRITICAL" in logs:
        return "Critical"

    elif "ERROR" in logs:
        return "High"

    elif "WARNING" in logs:
        return "Medium"

    else:
        return "Low"