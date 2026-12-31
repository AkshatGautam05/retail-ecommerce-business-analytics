-- The Python pipeline creates/replaces the raw Olist tables.
-- This file adds primary keys and indexes after data loading.
-- Constraints are added only when the source data passes validation.

CREATE INDEX IF NOT EXISTS idx_olist_orders_customer
    ON olist_orders (customer_id);
CREATE INDEX IF NOT EXISTS idx_olist_orders_purchase_ts
    ON olist_orders (order_purchase_timestamp);
CREATE INDEX IF NOT EXISTS idx_olist_items_order
    ON olist_order_items (order_id);
CREATE INDEX IF NOT EXISTS idx_olist_items_product
    ON olist_order_items (product_id);
CREATE INDEX IF NOT EXISTS idx_olist_items_seller
    ON olist_order_items (seller_id);
CREATE INDEX IF NOT EXISTS idx_olist_payments_order
    ON olist_payments (order_id);
CREATE INDEX IF NOT EXISTS idx_olist_reviews_order
    ON olist_reviews (order_id);
