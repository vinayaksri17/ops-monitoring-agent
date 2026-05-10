# excel_logger.py
import openpyxl
import os

EXCEL_FILE = 'incident_log.xlsx'

def init_excel():
    if not os.path.exists(EXCEL_FILE):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = 'Incident Log'
        ws.append([
            'Timestamp',
            'Affected Metrics',
            'Severity',
            'Current Values',
            'Normal Averages',
            'Z-Scores',
            'Llama Report'
        ])
        wb.save(EXCEL_FILE)
        print(f'  [EXCEL] Created new incident log: {EXCEL_FILE}')

def get_severity(report):
    for line in report.split('\n'):
        clean_line = line.replace('*', '').replace('#', '').strip()
        if clean_line.startswith('SEVERITY:'):
            return clean_line.replace('SEVERITY:', '').strip()
    return 'Unknown'

def log_incident(anomalies, report):
    init_excel()
    wb = openpyxl.load_workbook(EXCEL_FILE)
    ws = wb.active

    timestamp = anomalies[0]['timestamp']
    metrics = ', '.join([a['metric'] for a in anomalies])
    current_vals = ', '.join([str(a['current_value']) for a in anomalies])
    normal_avgs = ', '.join([str(a['normal_avg']) for a in anomalies])
    z_scores = ', '.join([str(a['z_score']) for a in anomalies])
    severity = get_severity(report)

    ws.append([
        timestamp,
        metrics,
        severity,
        current_vals,
        normal_avgs,
        z_scores,
        report
    ])

    wb.save(EXCEL_FILE)
    print(f'  [EXCEL] Incident logged to {EXCEL_FILE}')