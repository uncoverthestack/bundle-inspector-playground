# Databricks notebook source
# Posts the month's journals and writes down who approved them.
schema = dbutils.widgets.get("schema")
approved_by = dbutils.widgets.get("approved_by")

# COMMAND ----------

spark.sql(
    f"""
    CREATE OR REPLACE TABLE {schema}.journals AS
    SELECT entity, account, sum(amount) AS amount, '{approved_by}' AS approved_by
    FROM {schema}.ledger_entries
    GROUP BY entity, account
    """
)
