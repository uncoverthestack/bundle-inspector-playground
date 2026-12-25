-- One row per day, for the morning mail.
CREATE TABLE IF NOT EXISTS IDENTIFIER(:schema || '.daily_summary') (
  order_date DATE, orders BIGINT, revenue_gbp DOUBLE
);

DELETE FROM IDENTIFIER(:schema || '.daily_summary') WHERE order_date = :order_date;

INSERT INTO IDENTIFIER(:schema || '.daily_summary')
SELECT order_date, sum(orders), round(sum(revenue_gbp), 2)
FROM IDENTIFIER(:schema || '.revenue_by_country')
WHERE order_date = :order_date
GROUP BY order_date;
