-- Databricks notebook source
CREATE OR REPLACE TABLE IDENTIFIER(:schema || '.refund_totals') AS
SELECT
  country,
  count(*) AS refunds,
  round(sum(amount_gbp), 2) AS refunded_gbp
FROM IDENTIFIER(:schema || '.refunds_today')
WHERE order_date = :order_date
GROUP BY country
