# Databricks notebook source
# Lands one country's orders for one day as a JSON file.
# It makes the orders up, so the bundle runs without a real shop behind it.
import json
import random

country = dbutils.widgets.get("country")
currency = dbutils.widgets.get("currency")
order_date = dbutils.widgets.get("order_date")
landing_path = dbutils.widgets.get("landing_path")

# COMMAND ----------

products = {"mug": 9.5, "notebook": 4.0, "backpack": 59.0, "desk lamp": 34.0}
rates = {"GBP": 1.0, "EUR": 1.17, "PLN": 5.05, "SEK": 12.9}

# The same country and day always give the same orders.
rng = random.Random(f"{country}-{order_date}")
orders = []
for number in range(rng.randint(40, 80)):
    product = rng.choice(list(products))
    quantity = rng.randint(1, 4)
    orders.append(
        {
            "order_id": f"{country}-{order_date}-{number}",
            "order_date": order_date,
            "country": country,
            "currency": currency,
            "product": product,
            "quantity": quantity,
            "amount": round(products[product] * quantity * rates[currency], 2),
            "refunded": rng.random() < 0.05,
        }
    )

# COMMAND ----------

folder = f"{landing_path}/orders/{order_date}"
dbutils.fs.mkdirs(folder)
dbutils.fs.put(f"{folder}/{country}.json", "\n".join(json.dumps(order) for order in orders), True)
print(f"Landed {len(orders)} orders for {country}")
