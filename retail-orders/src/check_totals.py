# Databricks notebook source
# Fails the run when a day's revenue is far from the day before.
schema = dbutils.widgets.get("schema")
order_date = dbutils.widgets.get("order_date")
largest_jump = float(dbutils.widgets.get("largest_jump"))

# COMMAND ----------

days = spark.sql(
    f"""
    SELECT order_date, revenue_gbp FROM {schema}.daily_summary
    WHERE order_date <= DATE'{order_date}'
    ORDER BY order_date DESC LIMIT 2
    """
).collect()
if len(days) == 2 and days[1].revenue_gbp:
    jump = abs(days[0].revenue_gbp / days[1].revenue_gbp - 1)
    if jump > largest_jump:
        raise ValueError(f"Revenue moved by {jump:.0%} since {days[1].order_date}")
