# E-Commerce Dataflow Pipeline

End-to-end data pipeline untuk analisis transaksi e-commerce menggunakan Brazilian Olist dataset.

## Arsitektur
## Stack

| Tool | Fungsi |
|---|---|
| Polars | Extract CSV ke DuckDB |
| DuckDB | Storage & query engine |
| dbt-duckdb | Transform (silver & gold layer) |
| Prefect | Orchestration & scheduling |

## Struktur Project
ecommerce-dataflow/

├── data/

│   ├── raw/          # CSV sumber (Olist dataset)

│   └── processed/

├── transform/        # dbt project

│   └── models/

│       ├── staging/  # silver layer (3 views)

│       └── marts/    # gold layer (fact tables)

├── warehouse/

│   └── ecommerce.duckdb

├── extract.py        # ingest CSV → bronze

├── flow.py           # Prefect pipeline

└── README.md

## Dataset

Brazilian E-Commerce Public Dataset by Olist — 100k+ orders, 9 tabel relasional.
Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Layer

- **Bronze** — raw data, 9 tabel langsung dari CSV
- **Silver** — data dibersihkan, tipe data dicast, kolom distandarisasi
- **Gold** — `fct_orders`: fact table dengan 99.441 baris, 14 metrik siap analisis

## Cara Menjalankan

```bash
# Install dependencies
pip install duckdb dbt-duckdb prefect polars pyarrow

# Jalankan pipeline
python flow.py

# Monitor di Prefect UI
prefect server start
# buka http://127.0.0.1:4200
```

## Key Metrics (fct_orders)

- Total orders: 99.441
- Kolom: delivery_days, total_revenue, total_items, customer_city, dll
- Pipeline selesai dalam < 30 detik di laptop biasa
