"""
Reels Catch-up Notification Evaluation Script
Started by Arjun, see Issue #3
"""

import pandas as pd
import numpy as np
from utils.experiment_helpers import calculate_lift, calculate_confidence_interval

def evaluate_experiment(data_path: str):
    df = pd.read_csv(data_path)
    
    # 1. Calculate Primary Metric: Reels DAU Lift
    # The manager mentioned a 2% lift, let's verify across cohorts.
    
    # 2. Analyze Push-Disable Rate
    # TODO: Chloe mentioned a logging bug in docs/incidents/2023-10-24-android-logging-bug.md
    # We need to adjust the opt_out_count for Android users on v12.4 before calculating the rate.
    
    # 3. Sentiment vs. Active Time Weighting
    # Arjun (PM) weights Sentiment (1 - opt_out_rate) at 40% and Active Time at 60%.
    # TODO: Calculate the final 'Success Score' for the 18-24 cohort.
    
    pass

if __name__ == "__main__":
    # evaluate_experiment('data/reels_exp_results.csv')
    print("Analysis script ready. Awaiting correction for Android logging bug.")