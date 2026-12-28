# Operations monitoring agent

Watches service metrics, flags unusual readings, and has a local Llama 3.2 model write the incident report. It then logs the incident in Excel and emails it.

**The metrics are simulated.** `data_generator.py` makes the readings, and the third check injects a spike so you can see the whole process. Nothing here is connected to a live service.

## How it works

| Step | File | What happens |
|---|---|---|
| Read | `data_generator.py` | Every 10 seconds, creates a reading of API latency, error rate, uptime and active users |
| Detect | `anomaly_detector.py` | Compares each metric with its previous 19 readings and flags a z-score above 3 |
| Explain | `ollama_client.py` | Asks Llama 3.2 for severity, likely cause, business impact and three actions |
| Log | `excel_logger.py` | Adds a row to `incident_log.xlsx` |
| Send | `email_sender.py` | Emails the report with the log attached |

Plain statistics decide whether something is wrong. The language model only writes the explanation, so it cannot raise or hide an alert. Its root cause is a guess from the numbers, not a diagnosis.

`incident_log.xlsx` holds two sample reports from the injected spike.

## Check

I ran the detector on fresh simulated data: it caught 200 of 200 injected spikes and raised no false alarms in 1,000 normal checks. This is an easy test. Normal readings stay inside a fixed range, and the spikes are about 20 times the usual level. Real metrics drift and have daily patterns, which this detector does not handle.

## Run it

1. Install [Ollama](https://ollama.com), then run `ollama pull llama3.2`.
2. Run `pip install -r requirements.txt`.
3. Create a `.env` file, which git ignores:

   ```
   GMAIL_ADDRESS=you@gmail.com
   GMAIL_APP_PASSWORD=your-app-password
   ALERT_RECIPIENT=you@gmail.com
   ```

4. Run `python main.py`. Press Ctrl+C to stop.

Change the interval, threshold and window in `config.py`.
