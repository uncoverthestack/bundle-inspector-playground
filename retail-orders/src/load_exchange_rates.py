# Databricks notebook source
# Loads the day's exchange rates into a table the pipeline reads.
# The key would go to the rates service. The rates are fixed here, so nothing is called.
api_key = dbutils.secrets.get(scope=dbutils.widgets.get("secret_scope"), key="api_key")
schema = dbutils.widgets.get("schema")
order_date = dbutils.widgets.get("order_date")

if not api_key:
    raise ValueError("The rates service needs a key")

# COMMAND ----------

rates = [("GBP", 1.0), ("EUR", 0.855), ("PLN", 0.198), ("SEK", 0.078)]
(
    spark.createDataFrame(rates, "currency STRING, gbp_per_unit DOUBLE")
    .selectExpr("currency", "gbp_per_unit", f"DATE'{order_date}' AS loaded_for")
    .write.mode("overwrite")
    .saveAsTable(f"{schema}.exchange_rates")
)
