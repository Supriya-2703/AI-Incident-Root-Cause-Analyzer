import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_logs(logs):

    prompt = f"""
You are an AI Site Reliability Engineer.

Analyze the following logs and provide:

1. Root Cause
2. Severity
3. Impact
4. Recommended Fix

Logs:
{logs}
"""

    payload = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)

        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)

        if response.status_code != 200:
            return "Error: Unable to get response from Ollama."

        result = response.json()

        return result.get("response", "No analysis generated.")

    except Exception as e:
        return f"Error occurred: {str(e)}"