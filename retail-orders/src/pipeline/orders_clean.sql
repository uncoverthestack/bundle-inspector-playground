-- Test orders and broken rows out, every amount in pounds.
CREATE OR REFRESH MATERIALIZED VIEW orders_clean (
  CONSTRAINT has_order_id EXPECT (order_id IS NOT NULL) ON VIOLATION DROP ROW,
  CONSTRAINT known_currency EXPECT (amount_gbp IS NOT NULL)
)
AS SELECT
  o.order_id,
  o.order_date,
  o.country,
  o.product,
  o.quantity,
  round(o.amount * r.gbp_per_unit, 2) AS amount_gbp,
  o.refunded
FROM orders_raw o
LEFT JOIN exchange_rates r ON r.currency = o.currency
WHERE o.amount >= ${min_order_value};
