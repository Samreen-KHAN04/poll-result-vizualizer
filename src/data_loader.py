import pandas as pd

def load_and_clean_data(file_path):
    df = pd.read_csv(file_path)
    # Remove empty rows
    df = df.dropna()
    # Standardize column names (lowercase and no spaces)
    df.columns = [c.lower().replace(' ', '_') for c in df.columns]
    return df