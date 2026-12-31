import pandas as pd


def select_orders(df, countries, low, high):
    """Return order_id, country, amount for the orders that pass the rule."""
    country_mask = df['country'].isin(countries)
    amount_mask = df['amount'].between(low,high,inclusive='both')
    vip_list = df['vip'] == True
    final_mask = country_mask & (amount_mask | vip_list)
    df = df.loc[final_mask, ['order_id', 'country', 'amount']]
    return df


