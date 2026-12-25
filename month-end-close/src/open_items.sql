-- Invoices that are still open, oldest first.
SELECT entity, invoice_id, amount, booked_on
FROM IDENTIFIER(:schema || '.unmatched_invoices')
WHERE booked_on < '{{opened_before}}'
ORDER BY booked_on
