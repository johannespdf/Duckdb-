import polars as pl
import duckdb
from pathlib import Path

RAW_DIR = Path("data/raw")
DB_PATH = "warehouse/ecommerce.duckdb"

TABLES = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}

def extract():
    con = duckdb.connect(DB_PATH)
    
    for table_name, filename in TABLES.items():
        filepath = RAW_DIR / filename
        print(f"Loading {filename} → bronze.{table_name}...")
        
        df = pl.read_csv(filepath, infer_schema_length=1000)
        con.execute(f"CREATE SCHEMA IF NOT EXISTS bronze")
        con.execute(f"CREATE OR REPLACE TABLE bronze.{table_name} AS SELECT * FROM df")
        
        row_count = con.execute(f"SELECT COUNT(*) FROM bronze.{table_name}").fetchone()[0]
        print(f"  ✓ {row_count:,} rows")
    
    con.close()
    print("\nExtract selesai. Database: warehouse/ecommerce.duckdb")

if __name__ == "__main__":
    extract()