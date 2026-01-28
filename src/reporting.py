
def build_summary(df_ok, df_errors, top_n=5):
    """Builds a summary report from the cleaned and error dataframes."""
    total_rows = len(df_ok) + len(df_errors)
    total_cleaned = len(df_ok)
    total_errors = len(df_errors)
    error_rate = (total_errors / total_rows) * 100 if total_rows > 0 else 0

    summary = {
        "total_rows": total_rows,
        "valid_rows": total_cleaned,
        "error_rows": total_errors,
        "error_rate_percent": error_rate,
        "top_error_codes": df_errors['error_code'].str.split('|').explode().value_counts().head(top_n).to_dict()
    }
    return summary

def top_errors(df_errors, top_n=5):
    """Returns the top N most common errors from the error dataframe."""
    return df_errors['error_code'].str.split('|').explode().value_counts().head(top_n).to_dict()