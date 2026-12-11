import pandas as pd

def load_data(file_path):
    df = pd.read_csv(file_path)

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    return df