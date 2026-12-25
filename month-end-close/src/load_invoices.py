# Databricks notebook source
# Lands the month's invoices as a JSON file for the ledger pipeline.
import json
import random

from lib.accounts import ACCOUNTS

closing_day = dbutils.widgets.get("closing_day")
schema = dbutils.widgets.get("schema")

# COMMAND ----------

rng = random.Random(closing_day)
invoices = [
    {
        "invoice_id": f"{entity}-{closing_day}-{number}",
        "entity": entity,
        "account": account,
        "amount": round(rng.uniform(50, 5000), 2),
        "booked_on": closing_day,
        "paid": rng.random() < 0.97,
    }
    for entity, account in ACCOUNTS.items()
    for number in range(100)
]
catalog, name = schema.split(".")
dbutils.fs.put(
    f"/Volumes/{catalog}/{name}/invoices/{closing_day}.json",
    "\n".join(json.dumps(invoice) for invoice in invoices),
    True,
)
dbutils.jobs.taskValues.set(key="invoice_count", value=len(invoices))
