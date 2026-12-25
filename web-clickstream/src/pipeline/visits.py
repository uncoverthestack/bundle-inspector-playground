"""Visits: page views of one visitor with no long gap between them."""

from pyspark import pipelines as dp

from shared.visits import number_visits


@dp.materialized_view(comment="One row per visit")
def visits():
    gap = int(spark.conf.get("visit_gap_minutes", "30"))
    return number_visits(spark.read.table("page_views_clean"), gap)


def add_market_table(market):
    @dp.materialized_view(name=f"visits_{market}", comment=f"Visits from {market}")
    def market_visits():
        return spark.read.table("visits").where(f"market = '{market}'")


# One table per market. The names are only known once the pipeline runs, so the
# Data flow page shows visits_{market} instead of guessing them.
for market in spark.conf.get("markets").split(","):
    add_market_table(market.strip())
