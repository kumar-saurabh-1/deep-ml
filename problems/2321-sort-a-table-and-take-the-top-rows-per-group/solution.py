import pandas as pd


def top_products_per_store(df, n):
    """Return each store's n best-selling products, sorted as described."""
    df_copy = df.sort_values(
        by=["store", "units", "product"],
        ascending=[True, False, True],
    )
    seen = {}
    keep = []
    for s in df_copy["store"]:
        count = seen.get(s, 0)
        keep.append(count < n)
        seen[s] = count + 1
    df_copy = df_copy[keep]
    return df_copy[["store", "product", "units"]].reset_index(drop=True)