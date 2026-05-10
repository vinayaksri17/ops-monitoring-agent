# ollama_client.py
import ollama
from config import OLLAMA_MODEL

def build_prompt(anomalies):
    anomaly_lines = ''
    for a in anomalies:
        anomaly_lines += (
            f"- Metric: {a['metric']}\n"
            f"  Current Value: {a['current_value']}\n"
            f"  Normal Average: {a['normal_avg']}\n"
            f"  Z-Score: {a['z_score']} (threshold: 3.0)\n"
            f"  Detected At: {a['timestamp']}\n\n"
        )
    prompt = (
        "You are an operations analyst for a SaaS company.\n"
        "The monitoring system has detected the following service anomalies:\n\n"
        + anomaly_lines +
        "\nGenerate a structured incident report with exactly these sections:\n\n"
        "SEVERITY: [Critical / High / Medium / Low]\n"
        "AFFECTED METRICS: [list the metrics]\n"
        "ROOT CAUSE HYPOTHESIS: [2-3 sentences explaining likely cause]\n"
        "BUSINESS IMPACT: [1-2 sentences on what this means for users/revenue]\n"
        "RECOMMENDED ACTIONS: [3 bullet points of what ops team should do now]\n"
        "STATUS: Under Investigation\n\n"
        "Keep it professional, concise, and action-oriented."
    )
    return prompt

def generate_incident_report(anomalies):
    prompt = build_prompt(anomalies)
    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[{'role': 'user', 'content': prompt}]
    )
    return response['message']['content']