# Databricks notebook source
# Keeps a record of the days with no orders at all.
schema = dbutils.widgets.get("schema")
order_date = dbutils.widgets.get("order_date")
order_count = dbutils.jobs.taskValues.get(taskKey="count_orders", key="order_count", debugValue=0)

# COMMAND ----------

spark.sql(f"CREATE TABLE IF NOT EXISTS {schema}.quiet_days (order_date DATE, order_count INT)")
spark.sql(f"INSERT INTO {schema}.quiet_days VALUES (DATE'{order_date}', {order_count})")
