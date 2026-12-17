-- Exercise: correct the balance when a scanner resends a movement.
-- The runner supplies :start and :order_id. Return one row and one column.
SELECT :start - COALESCE(SUM(quantity), 0) AS remaining
FROM raw_scans
WHERE order_id = :order_id;
