import pandas as pd

def extract(filepath):
    df = pd.read_csv(filepath)
    print(f"[Extract] Loaded {len(df)} rows from {filepath}")
    return df