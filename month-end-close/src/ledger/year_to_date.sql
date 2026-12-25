CREATE OR REFRESH MATERIALIZED VIEW year_to_date
AS SELECT entity, sum(amount) AS amount
FROM ledger_entries
WHERE CAST(year(booked_on) AS STRING) = '${fiscal_year}'
GROUP BY entity;
