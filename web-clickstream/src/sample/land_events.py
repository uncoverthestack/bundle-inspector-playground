# Databricks notebook source
# Makes up an hour of events for one channel and lands them as a JSON file.
import json
import random
import uuid
from datetime import datetime, timedelta, timezone

channel = dbutils.widgets.get("channel")
events_path = dbutils.widgets.get("events_path")

# COMMAND ----------

campaigns = ["spring_sale", "newsletter", "search_ads"]
now = datetime.now(timezone.utc)
events = []
for visitor in range(200):
    visitor_id = f"{channel}-{uuid.uuid4().hex[:8]}"
    market = random.choice(["uk", "germany", "poland"])
    campaign = random.choice(campaigns)
    agent = "SearchBot/2.1" if random.random() < 0.1 else "Mozilla/5.0"
    started = now - timedelta(minutes=random.randint(5, 60))
    pages = random.randint(1, 8)
    kinds = ["view"] * pages + (["purchase"] if random.random() < 0.15 else [])
    for step, kind in enumerate(kinds):
        events.append(
            {
                "event_id": uuid.uuid4().hex,
                "visitor_id": visitor_id,
                "kind": kind,
                "page": random.choice(["/", "/mugs", "/lamps", "/basket"]),
                "market": market,
                "campaign": campaign,
                "amount": round(random.uniform(5, 120), 2) if kind == "purchase" else None,
                "user_agent": agent,
                "happened_at": (started + timedelta(seconds=40 * step)).isoformat(),
            }
        )

# COMMAND ----------

dbutils.fs.mkdirs(f"{events_path}/{channel}")
file = f"{events_path}/{channel}/{now:%Y%m%dT%H%M%S}.json"
dbutils.fs.put(file, "\n".join(json.dumps(event) for event in events), True)
print(f"Landed {len(events)} events in {file}")
