# main.py
import time
import pandas as pd
from data_generator import generate_metric_row, build_history_df
from anomaly_detector import detect_anomalies
from ollama_client import generate_incident_report
from email_sender import send_incident_email
from excel_logger import log_incident, get_severity
from config import MONITOR_INTERVAL_SECONDS

def run_monitoring_loop():
    print('OPS MONITORING AGENT STARTED')
    print(f'Checking every {MONITOR_INTERVAL_SECONDS} seconds...\n')

    df = build_history_df(n_rows=25, spike_at_end=False)

    cycle = 0
    while True:
        cycle += 1

        inject = (cycle == 3)
        new_row = generate_metric_row(inject_spike=inject)
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

        print(f'[Cycle {cycle}] Timestamp: {new_row["timestamp"]}')
        if inject:
            print('  *** SPIKE INJECTED FOR DEMO ***')

        anomalies = detect_anomalies(df)

        if anomalies:
            print(f'  ANOMALY DETECTED: {len(anomalies)} metric(s) flagged')
            print('  Calling Llama via Ollama for incident analysis...')

            report = generate_incident_report(anomalies)
            severity = get_severity(report)

            print('\n--- LLAMA INCIDENT REPORT ---')
            print(report)
            print('-----------------------------\n')

            log_incident(anomalies, report)
            send_incident_email(report, len(anomalies), severity)
        else:
            print('  All metrics normal.')

        time.sleep(MONITOR_INTERVAL_SECONDS)

if __name__ == '__main__':
    run_monitoring_loop()