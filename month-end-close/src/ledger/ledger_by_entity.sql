CREATE OR REFRESH MATERIALIZED VIEW ledger_by_entity
AS SELECT entity, account, count(*) AS invoices, sum(amount) AS amount
FROM ledger_entires
GROUP BY entity, account;
