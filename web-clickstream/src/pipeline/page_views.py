"""Page views: as they landed, then without bots."""

from pyspark import pipelines as dp
from pyspark.sql import functions as F

EVENTS = "event_id STRING, visitor_id STRING, kind STRING, page STRING, market STRING, \
campaign STRING, amount DOUBLE, user_agent STRING, happened_at TIMESTAMP"


def read_events(channel):
    path = spark.conf.get("events_path")
    return (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "json")
        .schema(EVENTS)
        .load(f"{path}/{channel}")
        .withColumn("channel", F.lit(channel))
    )


@dp.table(comment="Every page view of the website, as it landed")
def page_views_raw():
    return read_events("web").where("kind = 'view'")


@dp.table(comment="Page views by people")
@dp.expect_or_drop("has_visitor", "visitor_id IS NOT NULL")
@dp.expect("known_market", "market IS NOT NULL")
def page_views_clean():
    views = spark.readStream.table("page_views_raw")
    return views.where(~F.lower("user_agent").contains("bot"))


# Purchases come from two places and end up in one table.
dp.create_streaming_table("purchases", comment="Purchases on the website and in the app")


@dp.append_flow(target="purchases")
def purchases_web():
    return read_events("web").where("kind = 'purchase'")


@dp.append_flow(target="purchases")
def purchases_app():
    return read_events("app").where("kind = 'purchase'")
