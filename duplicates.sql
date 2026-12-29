-- The same check in SQL: find rows that appear more than once.
SELECT order_id, date, product, amount, COUNT(*) AS times_seen
FROM sales
GROUP BY order_id, date, product, amount
HAVING COUNT(*) > 1;

-- The clean total: count each order only once.
SELECT SUM(amount) AS clean_total
FROM (SELECT DISTINCT order_id, date, product, amount FROM sales) AS clean_sales;
