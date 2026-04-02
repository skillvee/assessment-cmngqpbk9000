import numpy as np
from scipy import stats

def calculate_lift(control_metric, treatment_metric):
    if control_metric == 0: return 0
    return (treatment_metric - control_metric) / control_metric

def calculate_confidence_interval(data, confidence=0.95):
    n = len(data)
    m, se = np.mean(data), stats.sem(data)
    h = se * stats.t.ppf((1 + confidence) / 2., n-1)
    return m-h, m+h

def apply_android_correction(raw_count, version):
    """
    Applies correction factor for Android v12.4 logging bug.
    Chloe Dubois: 'It’s making the push-disable rate look roughly 20% higher than it actually is.'
    """
    if version == '12.4':
        return raw_count / 1.2
    return raw_count