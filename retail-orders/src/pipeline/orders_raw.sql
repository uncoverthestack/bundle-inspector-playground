-- Every landed file, as it arrived.
CREATE OR REFRESH STREAMING TABLE orders_raw
COMMENT 'Orders as they landed, one row per order'
AS SELECT
  *,
  _metadata.file_path AS source_file
FROM STREAM read_files(
  '${landing_path}/orders/',
  format => 'json',
  schemaHints => 'order_date DATE, amount DOUBLE, quantity INT, refunded BOOLEAN'
);
