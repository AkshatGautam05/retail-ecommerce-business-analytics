from pathlib import Path
from src.config import REPORTS_DIR

def write_summary(data, outputs):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    orders = data["orders"]
    items = data["order_items"]
    delivered = orders[orders["order_status"].eq("delivered")]
    item_sales = items.groupby("order_id")["price"].sum()
    delivered_sales = delivered["order_id"].map(item_sales).fillna(0).sum()

    top_category = outputs["category"].head(5)
    segments = outputs["rfm"]["segment"].value_counts()

    lines = [
        "# Retail & E-commerce Analytics — Data-Driven Summary",
        "",
        "## Scope and metric caveats",
        f"- Source order records: {len(orders):,}",
        f"- Delivered orders: {len(delivered):,}",
        f"- Item sales for delivered orders: {delivered_sales:,.2f}",
        "- Item sales are the sum of order-item prices; they are not net profit.",
        "- The dataset does not provide product costs or full operating expenses.",
        "",
        "## Top product categories by item sales",
    ]
    for _, row in top_category.iterrows():
        lines.append(
            f"- {row['product_category_name']}: {row['item_sales']:,.2f} "
            f"across {int(row['units']):,} item lines"
        )
    lines += ["", "## RFM customer segments"]
    for segment, count in segments.items():
        lines.append(f"- {segment}: {count:,} customers")
    lines += [
        "",
        "## Recommended management questions",
        "- Review high-sales categories for availability and supplier concentration.",
        "- Investigate categories with high sales but weak customer review scores.",
        "- Prioritize delivery-delay reduction in states with high order volume.",
        "- Design retention campaigns for At Risk and Hibernating RFM segments.",
        "- Compare freight burden across regions before changing shipping policies.",
        "",
        "## Interpretation warning",
        "Recommendations should be validated against the generated CSVs and Power BI report. "
        "This report is generated from the downloaded dataset; it does not invent results."
    ]
    (REPORTS_DIR / "business_insights.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Written {REPORTS_DIR / 'business_insights.md'}")
