# Databricks notebook source
# Counts one entity's invoices that have no payment.
entity = dbutils.widgets.get("entity")
account = dbutils.widgets.get("account")
schema = dbutils.widgets.get("schema")

# COMMAND ----------

unmatched = spark.table(f"{schema}.unmatched_invoices").where(
    f"entity = '{entity}' AND account = '{account}'"
)
dbutils.jobs.taskValues.set(key="unmatched", value=unmatched.count())
