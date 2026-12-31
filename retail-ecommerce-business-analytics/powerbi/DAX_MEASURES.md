# Power BI DAX Measures

Create these measures after importing the SQL views / source tables. Adjust table names to match the names used in Power BI.

## Base measures

```dax
Total Item Sales =
SUM(olist_order_items[price])

Total Freight =
SUM(olist_order_items[freight_value])

Item Lines =
COUNTROWS(olist_order_items)

Total Orders =
DISTINCTCOUNT(olist_orders[order_id])

Delivered Orders =
CALCULATE(
    DISTINCTCOUNT(olist_orders[order_id]),
    olist_orders[order_status] = "delivered"
)

Average Order Value =
DIVIDE([Total Item Sales], [Delivered Orders], 0)

Average Review Score =
AVERAGE(olist_reviews[review_score])
```

## Delivery measures

Use `vw_delivery_performance` as a separate table.

```dax
Average Delivery Days =
AVERAGE(vw_delivery_performance[delivery_days])

Late Delivered Orders =
CALCULATE(
    DISTINCTCOUNT(vw_delivery_performance[order_id]),
    vw_delivery_performance[delivered_late] = 1
)

Late Delivery Rate =
DIVIDE(
    [Late Delivered Orders],
    DISTINCTCOUNT(vw_delivery_performance[order_id]),
    0
)
```

## Customer measures

```dax
Unique Customers =
DISTINCTCOUNT(olist_customers[customer_unique_id])

Repeat Customers =
COUNTROWS(
    FILTER(
        VALUES(olist_customers[customer_unique_id]),
        CALCULATE(DISTINCTCOUNT(olist_orders[order_id])) > 1
    )
)

Repeat Customer Rate =
DIVIDE([Repeat Customers], [Unique Customers], 0)
```

## Important modelling guidance
- Create a proper Date table and mark it as the date table.
- Relate the Date table to `olist_orders[order_purchase_timestamp]`.
- Use one-to-many relationships from dimensions to facts where the key grain permits it.
- Do not create a direct many-to-many relationship between raw order items, payments and reviews.
- Prefer SQL views already aggregated at order/category/state grain for overview visuals.
- Format sales and freight as currency in BRL (R$), since the dataset is Brazilian.
- Do not call item sales “profit”; product cost and operating expense data are unavailable.
