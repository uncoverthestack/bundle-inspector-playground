"""Shared by the pipeline and the conversion model."""

from pyspark.sql import DataFrame, Window
from pyspark.sql import functions as F


def number_visits(views: DataFrame, gap_minutes: int) -> DataFrame:
    """Groups each visitor's page views into visits. A gap longer than gap_minutes starts a new one."""
    in_order = Window.partitionBy("visitor_id").orderBy("happened_at")
    minutes_since_last = (
        F.col("happened_at").cast("long") - F.lag("happened_at").over(in_order).cast("long")
    ) / 60
    numbered = views.withColumn(
        "visit_number",
        F.sum(F.when(minutes_since_last > gap_minutes, 1).otherwise(0)).over(in_order),
    )
    return numbered.groupBy("visitor_id", "visit_number").agg(
        F.first("market").alias("market"),
        F.first("campaign").alias("campaign"),
        F.min("happened_at").alias("started_at"),
        F.max("happened_at").alias("ended_at"),
        F.count("*").alias("pages"),
    )
