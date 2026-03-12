import pandas as pd
import pathlib
import argparse

BASE = pathlib.Path(__file__).parent
RAW = BASE / "data/raw"
PROCESSED = BASE / "data/processed"


def parse_date(val):
    for fmt in ('%Y-%m-%d', '%d/%m/%Y', '%m-%d-%Y'):
        try:
            return pd.to_datetime(val, format=fmt)
        except:
            pass
    return pd.NaT


def clean_customers():

    df = pd.read_csv(RAW / "customers.csv")

    before = len(df)

    # strip whitespace
    df['name'] = df['name'].str.strip()
    df['region'] = df['region'].str.strip()

    # lowercase email
    df['email'] = df['email'].str.lower()

    # email validation
    df['is_valid_email'] = df['email'].apply(
        lambda x: False if pd.isna(x) or '@' not in x or '.' not in x else True
    )

    # parse signup_date
    df['signup_date'] = pd.to_datetime(df['signup_date'], errors='coerce')

    # fill missing region
    df['region'] = df['region'].fillna("Unknown")

    # remove duplicates
    df = df.sort_values('signup_date').drop_duplicates(
        subset=['customer_id'], keep='last'
    )

    after = len(df)

    df.to_csv(PROCESSED / "customers_clean.csv", index=False)

    print("CUSTOMERS CLEANING REPORT")
    print("Rows before:", before)
    print("Rows after:", after)
    print("Duplicates removed:", before - after)


def clean_orders():

    df = pd.read_csv(RAW / "orders.csv")

    before = len(df)

    df['order_date'] = df['order_date'].apply(parse_date)

    df = df.dropna(subset=['customer_id', 'order_id'], how='all')

    # fill missing amount with median by product
    df['amount'] = df.groupby('product')['amount'].transform(
        lambda x: x.fillna(x.median())
    )

    # normalize status
    status_map = {
        'done': 'completed',
        'complete': 'completed',
        'completed': 'completed',
        'pending': 'pending',
        'cancelled': 'cancelled',
        'canceled': 'cancelled',
        'refunded': 'refunded'
    }

    df['status'] = df['status'].str.lower().map(status_map)

    # year month
    df['order_year_month'] = df['order_date'].dt.strftime('%Y-%m')

    after = len(df)

    df.to_csv(PROCESSED / "orders_clean.csv", index=False)

    print("\nORDERS CLEANING REPORT")
    print("Rows before:", before)
    print("Rows after:", after)


if __name__ == "__main__":
    clean_customers()
    clean_orders()