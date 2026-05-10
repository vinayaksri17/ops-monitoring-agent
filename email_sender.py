# email_sender.py
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from dotenv import load_dotenv

load_dotenv()

EXCEL_FILE = 'incident_log.xlsx'

def send_incident_email(report_text, anomaly_count, severity='Unknown'):
    sender = os.getenv('GMAIL_ADDRESS')
    password = os.getenv('GMAIL_APP_PASSWORD')
    recipient = os.getenv('ALERT_RECIPIENT')

    subject = f'[OPS ALERT] {severity} | {anomaly_count} Anomaly(s) Detected — Incident Report'

    msg = MIMEMultipart()
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = recipient

    body = MIMEText(report_text, 'plain')
    msg.attach(body)

    if os.path.exists(EXCEL_FILE):
        with open(EXCEL_FILE, 'rb') as f:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header(
                'Content-Disposition',
                'attachment; filename=incident_log.xlsx'
            )
            msg.attach(part)
        print(f'  [EMAIL] Excel log attached to email')

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(sender, password)
        server.sendmail(sender, recipient, msg.as_string())

    print(f'  [EMAIL SENT] Incident report emailed to {recipient}')