import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    shape = df.shape
    df_summary = pd.DataFrame()
    df_summary["column"] = df.columns
    df_summary["dtype"] = df.dtypes.astype(str).values
    df_summary["missing"] = df.isna().sum().values
    df_summary["unique"] = df.nunique().values

    return (shape, df_summary)