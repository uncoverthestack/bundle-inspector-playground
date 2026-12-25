# Databricks notebook source
# Removes landed files older than keep_days. The tables keep every order.
from datetime import date, timedelta

landing_path = dbutils.widgets.get("landing_path")
keep_days = int(dbutils.widgets.get("keep_days"))

# COMMAND ----------

oldest = (date.today() - timedelta(days=keep_days)).isoformat()
for folder in dbutils.fs.ls(f"{landing_path}/orders"):
    if folder.name.strip("/") < oldest:
        dbutils.fs.rm(folder.path, True)
        print(f"Removed {folder.name}")
