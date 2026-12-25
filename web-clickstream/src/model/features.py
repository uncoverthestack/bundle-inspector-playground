"""Turns visits and purchases into rows a model can learn from."""


def visit_features(spark, schema):
    return spark.sql(
        f"""
        SELECT v.visitor_id, sum(v.pages) AS pages, count(*) AS visits,
               max(p.visitor_id IS NOT NULL) AS bought
        FROM {schema}.visits v
        LEFT JOIN (SELECT DISTINCT visitor_id FROM {schema}.purchases) p USING (visitor_id)
        GROUP BY v.visitor_id
        """
    ).toPandas()
