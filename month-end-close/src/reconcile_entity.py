# Databricks notebook source
# Lists one entity's invoices that have no payment.
entity = dbutils.widgets.get("entity")
account = dbutils.widgets.get("account")
schema = dbutils.widgets.get("schema")

# COMMAND ----------

unmatched = spark.table(f"{schema}.ledger_entries").where(
    f"entity = '{entity}' AND account = '{account}' AND NOT paid"
)
spark.sql(f"CREATE TABLE IF NOT EXISTS {schema}.unmatched_invoices LIKE {schema}.ledger_entries")
unmatched.write.mode("append").saveAsTable(f"{schema}.unmatched_invoices")
dbutils.jobs.taskValues.set(key="unmatched", value=unmatched.count())
