# Power BI Dashboard Build Guide

Connect Power BI Desktop to PostgreSQL:
1. Home → Get Data → PostgreSQL database.
2. Server: `localhost`; Database: `olist_analytics`.
3. Select Import mode for a straightforward portfolio build.
4. Load `vw_monthly_sales`, `vw_category_performance`, `vw_state_performance`, `vw_delivery_performance`, `vw_payment_performance`, `vw_sales_overview`.
5. Optionally load source tables and `customer_rfm.csv` (Get Data → Text/CSV) for detailed drill-through.
6. Create relationships and measures using `DAX_MEASURES.md`.

## Page 1 — Executive Overview
- KPI cards: Delivered Orders, Total Item Sales, Average Order Value, Average Review Score.
- Line chart: Item Sales by Month.
- Bar chart: Item Sales by State.
- Donut chart: Order count by order status (load orders table).
- Slicers: Year, State.

## Page 2 — Product Performance
- Bar chart: Item Sales by Category.
- Bar chart: Item Lines by Category.
- Matrix: Category, Item Sales, Freight, Orders.
- Slicers: Category, Month.

## Page 3 — Customer Analytics
- Cards: Unique Customers, Repeat Customers, Repeat Customer Rate.
- Bar chart: Customer count by RFM segment.
- Table: Top customers by monetary value (use RFM output).
- Scatter chart: Frequency vs Monetary, legend by segment.

## Page 4 — Delivery & Payments
- KPI cards: Average Delivery Days, Late Delivery Rate.
- Column chart: Late delivery rate by State (build a state-level delivery view if desired).
- Bar chart: Payment Value by Payment Type.
- Column chart: Average Review Score by Delivery Status / delay group.

## Design recommendations
- Use a consistent 16:9 canvas.
- Keep 4–6 visuals per page.
- Use clear titles and currency formatting in BRL.
- Add tooltips and drill-through where useful.
- Display the data coverage period (2016–2018) in a subtitle.
- Add a note that the source data is historical and anonymized.
