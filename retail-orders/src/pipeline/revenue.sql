-- The two tables behind the sales dashboard.
CREATE OR REFRESH MATERIALIZED VIEW revenue_by_country
AS SELECT
  order_date,
  country,
  count(*) AS orders,
  round(avg(amount_gbp), 2) AS average_order_gbp,
  round(sum(amount_gbp), 2) AS revenue_gbp
FROM orders_clean
WHERE NOT refunded
GROUP BY order_date, country;

CREATE OR REFRESH MATERIALIZED VIEW top_products
AS SELECT
  product,
  sum(quantity) AS sold,
  round(sum(amount_gbp), 2) AS revenue_gbp
FROM orders_clean
WHERE NOT refunded
GROUP BY product;
