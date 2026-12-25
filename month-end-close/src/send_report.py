# Databricks notebook source
# The mail to the finance lead. Printed here instead of sent.
invoice_count = dbutils.widgets.get("invoice_count")
schema = dbutils.widgets.get("schema")
print(f"{invoice_count} invoices closed. Details are in {schema}.ledger_by_entity")
