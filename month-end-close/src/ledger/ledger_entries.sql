CREATE OR REFRESH STREAMING TABLE ledger_entries
COMMENT 'One row per invoice'
AS SELECT invoice_id, entity, account, amount, booked_on, paid
FROM STREAM read_files(
  '${invoice_path}',
  format => 'json',
  schemaHints => 'amount DOUBLE, booked_on DATE, paid BOOLEAN'
);
