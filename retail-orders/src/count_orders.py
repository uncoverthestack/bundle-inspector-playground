# Databricks notebook source
# Counts the day's landed orders. The any_orders task decides on this number.
order_date = dbutils.widgets.get("order_date")
landing_path = dbutils.widgets.get("landing_path")

# COMMAND ----------

order_count = spark.read.json(f"{landing_path}/orders/{order_date}/*.json").count()
dbutils.jobs.taskValues.set(key="order_count", value=order_count)
print(f"{order_count} orders on {order_date}")
