CREATE TABLE superstore (
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    customer_name VARCHAR(100),
    segment VARCHAR(50),
    country VARCHAR(50),
    city VARCHAR(50),
    state VARCHAR(50),
    region VARCHAR(50),
    product_id VARCHAR(50),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name TEXT,
    sales FLOAT,
    quantity INT,
    discount FLOAT,
    profit FLOAT,
    profit_margin FLOAT,
    processing_time INT,
    year INT,
    month INT,
    quarter INT
);

LOAD DATA INFILE 'Cleaned_Superstore.csv'
INTO TABLE superstore
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

SELECT year, SUM(sales) AS total_sales
FROM superstore
GROUP BY year
ORDER BY year;

SELECT month, SUM(sales) AS monthly_sales
FROM superstore
GROUP BY month
ORDER BY month;

SELECT category, SUM(sales) AS total_sales
FROM superstore
GROUP BY category
ORDER BY total_sales DESC;

SELECT category, SUM(profit) AS total_profit
FROM superstore
GROUP BY category
ORDER BY total_profit DESC;

SELECT discount, AVG(profit) AS avg_profit
FROM superstore
GROUP BY discount
ORDER BY discount;

SELECT customer_name, SUM(sales) AS total_sales
FROM superstore
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;

SELECT AVG(processing_time) AS avg_processing_days
FROM superstore;

SELECT region, SUM(sales) AS total_sales, SUM(profit) AS total_profit
FROM superstore
GROUP BY region;

SELECT product_name, SUM(profit) AS total_loss
FROM superstore
GROUP BY product_name
HAVING total_loss < 0
ORDER BY total_loss;

SELECT category, AVG(profit_margin) AS avg_margin
FROM superstore
GROUP BY category;
