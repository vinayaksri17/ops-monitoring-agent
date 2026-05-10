# anomaly_detector.py
from scipy import stats
from config import ZSCORE_THRESHOLD, ROLLING_WINDOW

METRICS_TO_WATCH = ['api_latency_ms', 'error_rate_pct', 'uptime_pct', 'active_users']

def detect_anomalies(df):
    '''
    Takes the full metrics DataFrame.
    Checks the LAST row against rolling window history.
    Returns: list of dicts describing each anomaly found.
    '''
    anomalies = []
    latest = df.iloc[-1]          # Most recent reading
    history = df.iloc[-ROLLING_WINDOW:-1]  # Previous N readings

    for metric in METRICS_TO_WATCH:
        historical_values = history[metric].values
        current_value = latest[metric]

        # Calculate Z-score of current value vs history
        z_score = abs(stats.zscore([*historical_values, current_value]))[-1]

        if z_score > ZSCORE_THRESHOLD:
            mean_val = historical_values.mean()
            anomalies.append({
                'metric':        metric,
                'current_value': round(current_value, 2),
                'normal_avg':    round(mean_val, 2),
                'z_score':       round(z_score, 2),
                'timestamp':     latest['timestamp']
            })
    return anomalies