# config.py

# How often the monitoring loop runs (in seconds)
MONITOR_INTERVAL_SECONDS = 10

# Z-score threshold above which a metric is flagged as anomaly
# 3.0 is standard. Lower = more sensitive. Higher = less sensitive.
ZSCORE_THRESHOLD = 3.0

# How many past readings to use when calculating 'normal'
ROLLING_WINDOW = 20

# llama model will be used 
OLLAMA_MODEL = 'llama3.2'

# Normal baseline ranges for metric simulation
NORMAL_RANGES = {
    'api_latency_ms': (180, 220),
    'error_rate_pct': (0.3, 0.8),
    'uptime_pct':     (99.5, 100.0),
    'active_users':   (800, 1200)
}