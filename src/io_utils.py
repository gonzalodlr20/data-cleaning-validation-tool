import pandas as pd

def load_file(file_path):
    """Load the contents of a file and return it as a pandas DataFrame."""
    df = pd.read_csv(file_path)
    return df

def save_clean_excel(df, file_path):
    """Save a cleaned DataFrame to an Excel file."""
    df.to_excel(file_path, index=False)

def save_error_csv(df, file_path):
    """Save a DataFrame containing error rows to a CSV file."""
    df.to_csv(file_path, index=False, encoding='utf-8')   