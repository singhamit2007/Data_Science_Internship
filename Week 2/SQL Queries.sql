CREATE DATABASE global_superstore_sql;
use global_superstore_sql;
describe sales;
DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    order_id INT,
    customer_name VARCHAR(100),
    order_date DATE,
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name VARCHAR(150),
    quantity INT,
    unit_price INT,
    total_price INT,
    region VARCHAR(50)
);

SHOW VARIABLES LIKE 'local_infile';
SET GLOBAL local_infile = 1;

/*  LOAD DATA LOCAL INFILE 'C:/Users/singh/Downloads/SQL_Sales_Dataset_200_Rows_CLEAN.csv'
INTO TABLE sales
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS;  */

TRUNCATE TABLE sales;

LOAD DATA LOCAL INFILE 'C:/Users/singh/Downloads/SQL_Sales_Dataset_200_Rows.csv'
INTO TABLE sales
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

SELECT COUNT(*) AS total_records
FROM sales;

select * from sales;


-- 1. Basic filtering
SELECT *
FROM sales
WHERE total_price > 10000
ORDER BY total_price DESC;

-- 2. Sales summary
SELECT
    category,
    COUNT(*) AS total_orders,
    SUM(total_price) AS total_revenue,
    AVG(total_price) AS average_order_value
FROM sales
GROUP BY category;

-- 3. Top 10 customers
SELECT
    customer_name,
    SUM(total_price) AS total_spent
FROM sales
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;

-- 4. Overall average order value
SELECT AVG(total_price) AS average_order_value
FROM sales;

-- 5. Sales classification using CASE
SELECT
    order_id,
    customer_name,
    total_price,
    CASE
        WHEN total_price >= 10000 THEN 'High'
        WHEN total_price >= 5000 THEN 'Medium'
        ELSE 'Low'
    END AS sales_level
FROM sales;

-- Create a customer summary table
CREATE TABLE customer_summary AS
SELECT
    customer_name,
    SUM(total_price) AS total_spent
FROM sales
GROUP BY customer_name;

-- 6. JOIN sales with customer summary
SELECT
    s.order_id,
    s.customer_name,
    s.total_price,
    c.total_spent
FROM sales AS s
JOIN customer_summary AS c
    ON s.customer_name = c.customer_name
LIMIT 10;

-- 7. Sales above average
SELECT
    order_id,
    customer_name,
    total_price
FROM sales
WHERE total_price > (
    SELECT AVG(total_price)
    FROM sales
)
ORDER BY total_price DESC;