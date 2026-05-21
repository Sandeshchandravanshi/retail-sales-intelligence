-- ============================================================
-- FILE: sql/queries.sql
-- PURPOSE: SQL queries for business analysis in MySQL
-- Run these in MySQL Workbench or after setup_db.py
-- ============================================================

-- ─────────────────────────────────────────────
-- SETUP: Create database and use it
-- ─────────────────────────────────────────────
CREATE DATABASE IF NOT EXISTS retail_sales_db;
USE retail_sales_db;

-- ─────────────────────────────────────────────
-- TABLE STRUCTURE (auto-created by setup_db.py)
-- Shown here for reference
-- ─────────────────────────────────────────────
/*
CREATE TABLE IF NOT EXISTS sales (
    row_id        INT,
    order_id      VARCHAR(50),
    order_date    DATE,
    ship_date     DATE,
    ship_mode     VARCHAR(50),
    customer_id   VARCHAR(50),
    customer_name VARCHAR(100),
    segment       VARCHAR(50),
    country       VARCHAR(50),
    city          VARCHAR(100),
    state         VARCHAR(100),
    postal_code   VARCHAR(20),
    region        VARCHAR(50),
    product_id    VARCHAR(50),
    category      VARCHAR(50),
    sub_category  VARCHAR(50),
    product_name  VARCHAR(255),
    sales         DECIMAL(10,2)
);
*/

-- ─────────────────────────────────────────────
-- QUERY 1: Total Revenue Summary
-- What it does: Shows overall business performance
-- Interview tip: SUM() is an aggregate function
-- ─────────────────────────────────────────────
SELECT
    COUNT(DISTINCT order_id)   AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(SUM(sales), 2)       AS total_revenue,
    ROUND(AVG(sales), 2)       AS avg_order_value,
    ROUND(MAX(sales), 2)       AS max_sale,
    ROUND(MIN(sales), 2)       AS min_sale
FROM sales;

-- ─────────────────────────────────────────────
-- QUERY 2: Top 10 Products by Revenue
-- What it does: Ranks products by total sales
-- Interview tip: GROUP BY + ORDER BY + LIMIT
-- ─────────────────────────────────────────────
SELECT
    product_name,
    ROUND(SUM(sales), 2)  AS total_sales,
    COUNT(*)              AS times_ordered
FROM sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;

-- ─────────────────────────────────────────────
-- QUERY 3: Monthly Sales Trend
-- What it does: Sales broken down by year and month
-- Interview tip: DATE_FORMAT() extracts parts from dates
-- ─────────────────────────────────────────────
SELECT
    YEAR(order_date)                     AS order_year,
    MONTH(order_date)                    AS order_month,
    DATE_FORMAT(order_date, '%Y-%m')     AS year_month,
    ROUND(SUM(sales), 2)                 AS monthly_sales,
    COUNT(DISTINCT order_id)             AS orders_count
FROM sales
GROUP BY order_year, order_month, year_month
ORDER BY order_year, order_month;

-- ─────────────────────────────────────────────
-- QUERY 4: Region-wise Sales Performance
-- What it does: Compares performance across regions
-- Interview tip: Multiple aggregations in one GROUP BY
-- ─────────────────────────────────────────────
SELECT
    region,
    ROUND(SUM(sales), 2)           AS total_sales,
    ROUND(AVG(sales), 2)           AS avg_sale,
    COUNT(*)                       AS total_orders,
    COUNT(DISTINCT customer_id)    AS unique_customers,
    ROUND(SUM(sales) * 100.0 /
        (SELECT SUM(sales) FROM sales), 2) AS pct_of_total
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

-- ─────────────────────────────────────────────
-- QUERY 5: Category and Sub-Category Sales
-- What it does: Drills down from Category → Sub-Category
-- Interview tip: Nested GROUP BY to show hierarchy
-- ─────────────────────────────────────────────
SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2)   AS total_sales,
    COUNT(*)               AS no_of_orders,
    ROUND(AVG(sales), 2)   AS avg_sale
FROM sales
GROUP BY category, sub_category
ORDER BY category, total_sales DESC;

-- ─────────────────────────────────────────────
-- QUERY 6: Top 10 Customers by Revenue
-- What it does: Identifies best customers (CRM insight)
-- Interview tip: GROUP BY customer_name, use HAVING for filter
-- ─────────────────────────────────────────────
SELECT
    customer_name,
    customer_id,
    segment,
    ROUND(SUM(sales), 2)          AS total_spent,
    COUNT(DISTINCT order_id)      AS total_orders,
    ROUND(AVG(sales), 2)          AS avg_order_value
FROM sales
GROUP BY customer_name, customer_id, segment
ORDER BY total_spent DESC
LIMIT 10;

-- ─────────────────────────────────────────────
-- QUERY 7: Customer Segment Analysis
-- What it does: Which segment brings most revenue?
-- Interview tip: Segment = Consumer / Corporate / Home Office
-- ─────────────────────────────────────────────
SELECT
    segment,
    ROUND(SUM(sales), 2)           AS total_sales,
    COUNT(DISTINCT customer_id)    AS unique_customers,
    COUNT(DISTINCT order_id)       AS total_orders,
    ROUND(AVG(sales), 2)           AS avg_sale
FROM sales
GROUP BY segment
ORDER BY total_sales DESC;

-- ─────────────────────────────────────────────
-- QUERY 8: State-wise Top 10 Sales
-- What it does: Geographic analysis of where revenue comes from
-- Interview tip: State = geographic dimension analysis
-- ─────────────────────────────────────────────
SELECT
    state,
    ROUND(SUM(sales), 2)           AS total_sales,
    COUNT(DISTINCT customer_id)    AS unique_customers,
    COUNT(*)                       AS total_orders
FROM sales
GROUP BY state
ORDER BY total_sales DESC
LIMIT 10;

-- ─────────────────────────────────────────────
-- QUERY 9: Shipping Mode Performance
-- What it does: Which shipping mode is most used/profitable?
-- ─────────────────────────────────────────────
SELECT
    ship_mode,
    COUNT(*)                 AS total_orders,
    ROUND(SUM(sales), 2)     AS total_sales,
    ROUND(AVG(
        DATEDIFF(ship_date, order_date)
    ), 1)                    AS avg_shipping_days
FROM sales
GROUP BY ship_mode
ORDER BY total_orders DESC;

-- ─────────────────────────────────────────────
-- QUERY 10: Year-over-Year Growth
-- What it does: Compares annual revenue growth
-- Interview tip: Subquery to get previous year data
-- ─────────────────────────────────────────────
SELECT
    YEAR(order_date)         AS order_year,
    ROUND(SUM(sales), 2)     AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales
GROUP BY YEAR(order_date)
ORDER BY order_year;
