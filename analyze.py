import pandas as pd
import pathlib

BASE = pathlib.Path(__file__).parent
PROCESSED = BASE / "data/processed"
RAW = BASE / "data/raw"


def load_csv(path):
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        raise
    except pd.errors.EmptyDataError:
        raise


def main():

    customers = load_csv(PROCESSED / "customers_clean.csv")
    orders = load_csv(PROCESSED / "orders_clean.csv")
    orders['order_date'] = pd.to_datetime(orders['order_date'])
    products = load_csv(RAW / "products.csv")

    # merge orders + customers
    orders_with_customers = pd.merge(
        orders,
        customers,
        on="customer_id",
        how="left"
    )

    # merge products
    full_data = pd.merge(
        orders_with_customers,
        products,
        left_on="product",
        right_on="product_name",
        how="left"
    )

    print("Orders without customer:",
          full_data['name'].isna().sum())

    print("Orders without product:",
          full_data['product_name'].isna().sum())

    completed = full_data[full_data['status'] == 'completed']

    # monthly revenue
    monthly = completed.groupby('order_year_month')['amount'].sum().reset_index()
    monthly.to_csv(PROCESSED / "monthly_revenue.csv", index=False)

    # top customers
    top = completed.groupby(
        ['customer_id', 'name', 'region']
    )['amount'].sum().reset_index()

    top = top.rename(columns={'amount': 'total_spend'})

    top = top.sort_values('total_spend', ascending=False).head(10)

    latest_date = completed['order_date'].max()

    last_order = completed.groupby('customer_id')['order_date'].max().reset_index()

    last_order['churned'] = (latest_date - last_order['order_date']).dt.days > 90

    top = top.merge(last_order[['customer_id', 'churned']], on='customer_id', how='left')

    top.to_csv(PROCESSED / "top_customers.csv", index=False)

    # category performance
    cat = completed.groupby('category').agg(
        total_revenue=('amount', 'sum'),
        avg_order_value=('amount', 'mean'),
        num_orders=('amount', 'count')
    ).reset_index()

    cat.to_csv(PROCESSED / "category_performance.csv", index=False)

    # regional analysis
    region = full_data.groupby('region').agg(
        num_customers=('customer_id', 'nunique'),
        num_orders=('order_id', 'count'),
        total_revenue=('amount', 'sum')
    ).reset_index()

    region['avg_revenue_per_customer'] = (
        region['total_revenue'] / region['num_customers']
    )

    region.to_csv(PROCESSED / "regional_analysis.csv", index=False)


if __name__ == "__main__":
    main()