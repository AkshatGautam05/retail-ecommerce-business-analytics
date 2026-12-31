# Retail & E-commerce Business Intelligence and Sales Analytics

An end-to-end analytics portfolio project using the **Brazilian E-Commerce Public Dataset by Olist**.

## What this project does
- Validates and cleans the nine Olist CSV files with Python/Pandas.
- Loads cleaned data into PostgreSQL.
- Creates analytical SQL views for sales, products, customers, payments, reviews and delivery.
- Performs exploratory analysis and RFM customer segmentation.
- Provides Power BI dashboard specifications and DAX measures.
- Produces a concise business insights report from the actual dataset.

> **Data note:** Olist is historical Brazilian marketplace data (2016–2018), not live data and not Indian retail data. The source dataset contains approximately 100,000 orders. Download it separately; raw data is intentionally excluded from Git.

## 1. Dataset

Download from Kaggle:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Extract the nine CSV files into `data/raw/`:

- `olist_customers_dataset.csv`
- `olist_geolocation_dataset.csv`
- `olist_order_items_dataset.csv`
- `olist_order_payments_dataset.csv`
- `olist_order_reviews_dataset.csv`
- `olist_orders_dataset.csv`
- `olist_products_dataset.csv`
- `olist_sellers_dataset.csv`
- `product_category_name_translation.csv`

The geolocation file is large and optional for the core pipeline. All other eight files are required.

## 2. Project structure

```text
retail-ecommerce-business-analytics/
├── data/
│   ├── raw/                 # Downloaded Kaggle CSVs (not committed)
│   └── processed/           # Cleaned CSVs and generated outputs
├── notebooks/
│   └── exploratory_analysis.ipynb
├── reports/
├── sql/
│   ├── 01_schema.sql
│   └── 02_analytics_views.sql
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── data_pipeline.py
│   ├── analytics.py
│   └── report.py
├── powerbi/
│   ├── DAX_MEASURES.md
│   └── DASHBOARD_GUIDE.md
├── .env.example
├── .gitignore
├── requirements.txt
└── run_pipeline.py
```

## 3. Setup

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` with your PostgreSQL connection details.

Create a PostgreSQL database (for example, `olist_analytics`) using pgAdmin or:

```sql
CREATE DATABASE olist_analytics;
```

### Run the complete pipeline

Put the CSVs in `data/raw/`, then run:

```powershell
python run_pipeline.py
```

The pipeline cleans the data, writes processed CSVs, loads PostgreSQL tables, creates analytical views, and generates local analysis outputs.

To run without PostgreSQL and only produce cleaned data and analysis:

```powershell
python run_pipeline.py --skip-db
```

## 4. PostgreSQL connection

The project uses environment variables from `.env`:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=olist_analytics
DB_USER=postgres
DB_PASSWORD=change_me
```

Never commit `.env` or passwords to GitHub.

## 5. Analytical model

The source tables are loaded as `olist_*` tables. SQL views aggregate data at the correct grain to avoid double counting:
- `vw_sales_overview`
- `vw_monthly_sales`
- `vw_category_performance`
- `vw_state_performance`
- `vw_delivery_performance`
- `vw_payment_performance`
- `vw_customer_rfm`

**Important metric definitions**
- Item sales / merchandise value = sum of `price` from order items.
- Freight = sum of `freight_value`.
- Payments = sum of `payment_value` (not interchangeable with item sales).
- The source does not contain product acquisition costs, operating expenses, or returns cost. Therefore, this project does **not** claim to calculate net profit or true gross margin.
- An order may contain multiple items, payments, and reviews. Do not join all three raw child tables together and sum their values; that creates fan-out and inflated totals.
- `customer_id` is order-specific in this dataset. Use `customer_unique_id` to identify repeat customers.

## 6. Power BI
### Dashboard Preview

The following dashboard was built using Power BI Desktop and PostgreSQL analytical views.

![Retail E-commerce Power BI Dashboard](download.png)
The current Power BI report includes KPI cards, monthly sales trends, category-wise sales and state-wise sales analysis. Additional report pages can be developed using the supplied dashboard guide and DAX measures.

## 7. Suggested business questions

1. How do item sales and order volumes change month by month?
2. Which product categories contribute the most item sales?
3. Which states have the largest customer and sales base?
4. What proportion of delivered orders arrived after the estimated date?
5. Which payment methods are most frequently used?
6. Which customers are high-value, loyal, or at risk based on RFM?
7. How do review scores relate to delivery delays?

## 8. Resume description

**Retail & E-commerce Business Intelligence and Sales Analytics Platform**  
*Python, Pandas, PostgreSQL, SQL, Power BI, DAX*

- Built an end-to-end analytics pipeline to clean and transform multi-table e-commerce transaction data using Python and Pandas.
- Designed a PostgreSQL analytical database and SQL views to evaluate sales, product, customer, payment and delivery performance.
- Performed exploratory data analysis and RFM customer segmentation to identify customer-value patterns.
- Designed interactive Power BI dashboards with DAX measures for executive, product, customer and logistics reporting.
- Produced evidence-based business recommendations from historical marketplace data.

Only add quantified achievements after running the project and verifying the actual results.

## 9. Data source and attribution

Brazilian E-Commerce Public Dataset by Olist:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The dataset is distributed under CC BY-NC-SA 4.0. Review the dataset's current license and attribution requirements before redistributing data or derived dataset files.
