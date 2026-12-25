# Databricks notebook source
# Finds the day's refunded orders and passes on how many there are.
schema = dbutils.widgets.get("schema")
order_date = dbutils.widgets.get("order_date")

# COMMAND ----------

refunds = spark.table(f"{schema}.orders_clean").where(f"order_date = DATE'{order_date}' AND refunded")
refunds.write.mode("overwrite").saveAsTable(f"{schema}.refunds_today")
dbutils.jobs.taskValues.set(key="refund_count", value=refunds.count())
