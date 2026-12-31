import pandas as pd
import numpy as np
from src.config import REPORTS_DIR

def build_rfm(data):
    orders = data["orders"].copy()
    customers = data["customers"][["customer_id", "customer_unique_id"]].copy()
    items = data["order_items"][["order_id", "price"]].copy()

    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"], errors="coerce"
    )
    delivered = orders[orders["order_status"].eq("delivered")].copy()
    delivered = delivered.merge(customers, on="customer_id", how="left")
    order_value = items.groupby("order_id", as_index=False)["price"].sum()
    delivered = delivered.merge(order_value, on="order_id", how="left")
    delivered["price"] = delivered["price"].fillna(0)

    if delivered.empty:
        return pd.DataFrame(columns=[
            "customer_unique_id", "recency_days", "frequency",
            "monetary", "R_score", "F_score", "M_score", "segment"
        ])

    snapshot_date = delivered["order_purchase_timestamp"].max() + pd.Timedelta(days=1)
    rfm = delivered.groupby("customer_unique_id").agg(
        last_purchase=("order_purchase_timestamp", "max"),
        frequency=("order_id", "nunique"),
        monetary=("price", "sum")
    ).reset_index()

    rfm["recency_days"] = (snapshot_date - rfm["last_purchase"]).dt.days
    # Rank-based scoring handles tied values more robustly than fixed qcut bins.
    rfm["R_score"] = pd.qcut(
        rfm["recency_days"].rank(method="first", ascending=True),
        5, labels=[5, 4, 3, 2, 1]
    ).astype(int)
    rfm["F_score"] = pd.qcut(
        rfm["frequency"].rank(method="first"),
        5, labels=[1, 2, 3, 4, 5]
    ).astype(int)
    rfm["M_score"] = pd.qcut(
        rfm["monetary"].rank(method="first"),
        5, labels=[1, 2, 3, 4, 5]
    ).astype(int)

    def segment(row):
        if row.R_score >= 4 and row.F_score >= 4 and row.M_score >= 4:
            return "Champions"
        if row.R_score >= 3 and row.F_score >= 3:
            return "Loyal Customers"
        if row.R_score >= 4 and row.F_score <= 2:
            return "Recent Customers"
        if row.R_score <= 2 and row.F_score >= 3:
            return "At Risk"
        if row.R_score <= 2 and row.F_score <= 2:
            return "Hibernating"
        return "Potential Loyalists"

    rfm["segment"] = rfm.apply(segment, axis=1)
    return rfm

def create_analysis_outputs(data):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    orders = data["orders"].copy()
    items = data["order_items"].copy()
    orders["order_purchase_timestamp"] = pd.to_datetime(
        orders["order_purchase_timestamp"], errors="coerce"
    )

    delivered = orders[orders["order_status"].eq("delivered")]
    item_sales = items.groupby("order_id", as_index=False).agg(
        item_sales=("price", "sum"),
        freight=("freight_value", "sum")
    )
    sales = delivered[["order_id", "order_purchase_timestamp"]].merge(
        item_sales, on="order_id", how="left"
    )
    sales["month"] = sales["order_purchase_timestamp"].dt.to_period("M").astype(str)
    monthly = sales.groupby("month", as_index=False).agg(
        orders=("order_id", "nunique"),
        item_sales=("item_sales", "sum"),
        freight=("freight", "sum")
    )
    monthly.to_csv(REPORTS_DIR / "monthly_sales.csv", index=False)

    rfm = build_rfm(data)
    rfm.to_csv(REPORTS_DIR / "customer_rfm.csv", index=False)

    category = items.merge(
        data["products"][["product_id", "product_category_name"]],
        on="product_id", how="left"
    ).groupby("product_category_name", dropna=False).agg(
        item_sales=("price", "sum"),
        units=("order_item_id", "count")
    ).reset_index().sort_values("item_sales", ascending=False)
    category.to_csv(REPORTS_DIR / "category_performance.csv", index=False)

    print("\nANALYSIS OUTPUTS")
    print(f"Monthly sales rows: {len(monthly):,}")
    print(f"RFM customers: {len(rfm):,}")
    print(f"Product categories: {len(category):,}")
    if not monthly.empty:
        print(f"Total delivered item sales: {monthly['item_sales'].sum():,.2f}")
        print(f"Total delivered orders: {monthly['orders'].sum():,}")
    return {"monthly": monthly, "rfm": rfm, "category": category}
