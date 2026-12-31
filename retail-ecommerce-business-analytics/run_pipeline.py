import argparse
from pathlib import Path
from sqlalchemy import text
from src.config import RAW_DIR, PROCESSED_DIR, SQL_DIR, get_engine
from src.data_pipeline import read_source_files, clean_data, save_processed, print_data_quality
from src.analytics import create_analysis_outputs
from src.report import write_summary

def load_to_postgres(data, engine):
    # Tables are replaced on each run to make the pipeline reproducible.
    load_order = [
        "customers", "products", "sellers", "category_translation",
        "orders", "order_items", "payments", "reviews"
    ]
    for name in load_order:
        if name not in data:
            continue
        table_name = f"olist_{name}"
        df = data[name].copy()
        # PostgreSQL-compatible table names and pandas datetime handling.
        df.to_sql(table_name, engine, if_exists="replace", index=False, chunksize=5000)
        print(f"Loaded {table_name}: {len(df):,} rows")

    schema_sql = (SQL_DIR / "01_schema.sql").read_text(encoding="utf-8")
    views_sql = (SQL_DIR / "02_analytics_views.sql").read_text(encoding="utf-8")
    with engine.begin() as conn:
        conn.execute(text(schema_sql))
        conn.execute(text(views_sql))
    print("Created analytical views.")

def main():
    parser = argparse.ArgumentParser(description="Run the Olist analytics pipeline")
    parser.add_argument("--skip-db", action="store_true", help="Skip PostgreSQL loading")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    print("Reading source CSV files...")
    raw = read_source_files()
    print("Cleaning data...")
    cleaned = clean_data(raw)
    print_data_quality(cleaned)
    save_processed(cleaned)

    print("Generating analytics...")
    outputs = create_analysis_outputs(cleaned)
    write_summary(cleaned, outputs)

    if not args.skip_db:
        print("Loading PostgreSQL...")
        engine = get_engine()
        load_to_postgres(cleaned, engine)

    print("\nPipeline completed successfully.")

if __name__ == "__main__":
    main()
