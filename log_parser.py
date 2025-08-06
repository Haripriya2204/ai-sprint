import os
import openai
from typing import List, Dict

openai.api_key = os.getenv("OPENAI_API_KEY")

LLM_PROMPT = """
You are a DevOps AI assistant. Analyze the following log lines and identify any anomalies, errors, or unusual patterns. For each anomaly, return a JSON object with the line number, message, and a short reason why it is anomalous. If there are no anomalies, return an empty list.

Example output:
[
  {"line": 5, "message": "ERROR: Database connection failed.", "reason": "Database error"},
  {"line": 12, "message": "WARNING: High CPU usage detected.", "reason": "Resource warning"}
]
"""

def detect_anomalies(log_lines: List[str]) -> List[Dict]:
    if not log_lines:
        return []
    log_text = "\n".join(log_lines)
    prompt = LLM_PROMPT + "\n\nLogs:\n" + log_text
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful DevOps assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=512,
            temperature=0.2
        )
        content = response.choices[0].message["content"]
        # Try to parse the response as JSON
        import json
        try:
            anomalies = json.loads(content)
            if isinstance(anomalies, list):
                return anomalies
            else:
                return []
        except Exception:
            print("[LLM] Could not parse response as JSON:", content)
            return []
    except Exception as e:
        print(f"[LLM] OpenAI API error: {e}")
        return []
