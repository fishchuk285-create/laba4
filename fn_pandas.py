import pandas as pd

def create_summary_dataframe(data: dict) -> str:
    """Створює та повертає текстове представлення DataFrame."""
    df = pd.DataFrame(data)
    return str(df)