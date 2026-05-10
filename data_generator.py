# data_generator.py
import random
import pandas as pd
from datetime import datetime
from config import NORMAL_RANGES

def generate_metric_row(inject_spike=False):
    '''
    Returns a dict of one timestamped metrics reading.
    Set inject_spike=True to simulate an anomaly.
    '''
    row = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'api_latency_ms': random.uniform(*NORMAL_RANGES['api_latency_ms']),
        'error_rate_pct': random.uniform(*NORMAL_RANGES['error_rate_pct']),
        'uptime_pct':     random.uniform(*NORMAL_RANGES['uptime_pct']),
        'active_users':   random.uniform(*NORMAL_RANGES['active_users'])
    }
    if inject_spike:
        row['api_latency_ms'] = random.uniform(3500, 5000)  # Spike!
        row['error_rate_pct'] = random.uniform(15, 25)      # Spike!
    return row

def build_history_df(n_rows=25, spike_at_end=True):
    '''
    Builds a DataFrame of n_rows normal readings,
    then appends one spike row at the end for demo.
    '''
    rows = [generate_metric_row() for _ in range(n_rows)]
    if spike_at_end:
        rows.append(generate_metric_row(inject_spike=True))
    return pd.DataFrame(rows)