-- The same checks in SQL.

-- Clean text first: ignore extra outer spaces and letter case.
CREATE VIEW sales_clean AS
SELECT TRIM(CAST(order_id AS TEXT)) AS order_id,
       TRIM(CAST(date AS TEXT))     AS date,
       LOWER(TRIM(product))         AS product,
       amount
FROM sales;

-- 1. Duplicated rows
SELECT order_id, date, product, amount, COUNT(*) AS times_seen
FROM sales_clean
GROUP BY order_id, date, product, amount
HAVING COUNT(*) > 1;

-- 2. Same order_id with different data
SELECT order_id, COUNT(*) AS versions
FROM (SELECT DISTINCT * FROM sales_clean) AS d
WHERE order_id <> ''
GROUP BY order_id
HAVING COUNT(*) > 1;

-- 3. Missing values
SELECT *
FROM sales_clean
WHERE COALESCE(order_id, '') = ''
   OR COALESCE(date, '') = ''
   OR COALESCE(product, '') = ''
   OR COALESCE(TRIM(CAST(amount AS TEXT)), '') = '';

-- 4. Total with each repeated row counted once
SELECT SUM(amount) AS clean_total
FROM (SELECT DISTINCT * FROM sales_clean) AS clean_sales;
