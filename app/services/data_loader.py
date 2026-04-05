import pandas as pd

DATA_PATH = "app/data/customers.csv"

def load_customers() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)

def get_customer(customer_id: str):
    df = load_customers()
    row = df[df["customer_id"] == customer_id]
    if row.empty:
        return None
    return row.iloc[0].to_dict()
