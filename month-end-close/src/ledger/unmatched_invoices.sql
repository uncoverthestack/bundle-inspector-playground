CREATE OR REFRESH MATERIALIZED VIEW unmatched_invoices
COMMENT 'Invoices without a payment'
AS SELECT invoice_id, entity, account, amount, booked_on
FROM ledger_entries
WHERE NOT paid;
