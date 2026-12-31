# Retail & E-commerce Business Intelligence – Project Notes

## Dataset
- **Source:** Olist Brazilian E-Commerce Public Dataset (Kaggle).
- **Download date:** 31 December 2026.
- **Date coverage:** September 2016 – August 2018.
- **Number of source orders:** 99,441.
- **Number of delivered orders:** 96,478.

## Data quality
- **Missing values handled:** Document the missing-value treatment performed by the Python pipeline.
- **Duplicate rows removed:** Verify from the pipeline execution and cleaning code.
- **Invalid records filtered:** Verify from the pipeline execution and cleaning code.
- **Assumptions:**
  - Customer identity should use `customer_unique_id` for repeat purchase analysis.
  - Payment value, item price and freight are different measures.
  - Delivered orders used in delivery analysis require valid delivery timestamps.
  - Partial months at the beginning of the dataset should be interpreted carefully.

## Key findings

1. **Sales performance:** Total item sales were approximately R$13.22 million, with freight revenue of approximately R$2.20 million.
2. **Product performance:** Health & beauty was the leading category, generating approximately R$1.26 million in item sales.
3. **Geographical performance:** São Paulo was the leading state, generating approximately R$5.07 million in item sales.
4. **Monthly performance:** November 2017 recorded the highest monthly item sales, approximately R$987,765.
5. **Delivery performance:** Average delivery time was 12.56 days, with 8.11% of analysed orders marked late.
6. **Payment performance:** Credit cards accounted for approximately R$12.54 million in payment value, making them the dominant payment method.

## Business recommendations

1. Prioritise inventory planning and marketing analysis for high-performing categories such as health & beauty and watches & gifts.
2. Investigate logistics capacity and delivery delays, particularly in high-demand geographical markets.
3. Maintain a smooth credit-card checkout experience while supporting alternative payment methods.
4. Investigate seasonal demand patterns around November to improve inventory and promotional planning.

## Limitations

- Historical Brazilian marketplace dataset covering 2016–2018.
- No product acquisition cost or complete operating expenses, so actual profit cannot be calculated.
- Customer identity should use `customer_unique_id` for repeat purchase analysis.
- Payment value, item price and freight are different measures.
- The dataset represents marketplace activity, not necessarily the entire Brazilian e-commerce market.
- Delivery analysis excludes orders without the required delivery timestamps.