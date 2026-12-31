from pathlib import Path
import pandas as pd
from src.config import RAW_DIR, PROCESSED_DIR, FILES

DATE_COLUMNS = {
    "orders": [
        "order_purchase_timestamp", "order_approved_at",
        "order_delivered_carrier_date", "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "order_items": ["shipping_limit_date"],
    "reviews": ["review_creation_date", "review_answer_timestamp"],
}

NUMERIC_COLUMNS = {
    "order_items": ["order_item_id", "price", "freight_value"],
    "payments": ["payment_sequential", "payment_installments", "payment_value"],
    "reviews": ["review_score"],
    "products": [
        "product_name_lenght", "product_description_lenght",
        "product_photos_qty", "product_weight_g", "product_length_cm",
        "product_height_cm", "product_width_cm"
    ],
}

def read_source_files():
    data = {}
    missing = []
    for name, filename in FILES.items():
        path = RAW_DIR / filename
        if not path.exists():
            missing.append(filename)
            continue
        data[name] = pd.read_csv(path)
    if missing:
        raise FileNotFoundError(
            "Missing required CSV file(s) in data/raw/: " + ", ".join(missing)
        )
    return data

def clean_data(data):
    cleaned = {}
    for name, frame in data.items():
        df = frame.copy()
        df.columns = [c.strip().lower() for c in df.columns]
        df = df.drop_duplicates()

        for col in DATE_COLUMNS.get(name, []):
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors="coerce")

        for col in NUMERIC_COLUMNS.get(name, []):
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        if name == "products" and "product_category_name" in df.columns:
            df["product_category_name"] = (
                df["product_category_name"].fillna("unknown").str.strip()
            )

        if name == "reviews" and "review_score" in df.columns:
            df = df[df["review_score"].between(1, 5) | df["review_score"].isna()]

        if name == "order_items":
            for col in ["price", "freight_value"]:
                if col in df.columns:
                    df = df[df[col].isna() | (df[col] >= 0)]

        cleaned[name] = df

    # Translate category names where a translation is available.
    if "products" in cleaned and "category_translation" in cleaned:
        products = cleaned["products"]
        translation = cleaned["category_translation"]
        if {"product_category_name", "product_category_name_english"}.issubset(translation.columns):
            products = products.merge(
                translation[["product_category_name", "product_category_name_english"]],
                on="product_category_name", how="left"
            )
            products["product_category_name_english"] = (
                products["product_category_name_english"]
                .fillna(products["product_category_name"])
                .fillna("unknown")
            )
            cleaned["products"] = products

    return cleaned

def save_processed(data):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    for name, df in data.items():
        df.to_csv(PROCESSED_DIR / f"{name}.csv", index=False)
    print(f"Saved {len(data)} processed tables to {PROCESSED_DIR}")

def print_data_quality(data):
    print("\nDATA QUALITY SUMMARY")
    print("=" * 72)
    for name, df in data.items():
        print(f"\n{name}: {len(df):,} rows x {len(df.columns)} columns")
        print(f"Duplicate rows: {df.duplicated().sum():,}")
        missing = df.isna().sum()
        missing = missing[missing > 0].sort_values(ascending=False)
        if missing.empty:
            print("Missing values: none")
        else:
            print("Missing values:")
            print(missing.head(10).to_string())
