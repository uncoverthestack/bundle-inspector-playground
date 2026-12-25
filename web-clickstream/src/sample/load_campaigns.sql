-- Databricks notebook source
-- The marketing team's list. The pipeline reads it, but doesn't create it.
CREATE OR REPLACE TABLE IDENTIFIER(:schema || '.campaigns') AS
SELECT * FROM VALUES
  ('spring_sale', 1200.00),
  ('newsletter', 150.00),
  ('search_ads', 2400.00)
AS campaigns(campaign, budget)
