from backend.llm_engine import analyze_logs

def detect_severity(logs):

    logs = logs.upper()

    if "CRITICAL" in logs or "FAILED" in logs:
        return "Critical"

    elif "ERROR" in logs:
        return "High"

    elif "WARNING" in logs:
        return "Medium"

    else:
        return "Low"


def run_analysis(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        combined_logs = file.read()

    analysis = analyze_logs(combined_logs)

    severity = detect_severity(combined_logs)

    return {
        "analysis": analysis,
        "severity": severity
    }