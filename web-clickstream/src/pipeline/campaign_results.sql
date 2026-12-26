-- campaigns is loaded outside this pipeline, so the Data flow page draws it on the left.
CREATE OR REFRESH MATERIALIZED VIEW campaign_results
COMMENT 'What each campaign brought in'
AS
WITH visits_per_campaign AS (
  SELECT campaign, count(*) AS visits FROM visits GROUP BY campaign
),
sales_per_campaign AS (
  SELECT campaign, count(*) AS purchases, round(sum(amount), 2) AS revenue
  FROM purchases
  GROUP BY campaign
)
SELECT
  c.campaign,
  c.budget,
  coalesce(v.visits, 0) AS visits,
  coalesce(s.purchases, 0) AS purchases,
  coalesce(s.revenue, 0) AS revenue,
  round(coalesce(s.revenue, 0) / c.budget, 2) AS revenue_per_pound
FROM campaigns c
LEFT JOIN visits_per_campaign v USING (campaign)
LEFT JOIN sales_per_campaign s USING (campaign);
