-- Day 7: SQL Fundamentals
-- Author: Aditya Pandurang Shejole

-- 1. Create Tables
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    city VARCHAR(50)
);

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    category VARCHAR(50),
    quantity INT,
    price DECIMAL(10, 2),
    order_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- 2. Insert Sample Data
INSERT INTO customers (customer_id, customer_name, city) VALUES
(1, 'Asha', 'Pune'),
(2, 'Rohan', 'Mumbai'),
(3, 'Meera', 'Nagpur'),
(4, 'Kabir', 'Pune'),
(5, 'Priya', 'Nashik');

INSERT INTO orders (order_id, customer_id, category, quantity, price, order_date) VALUES
(101, 1, 'Electronics', 1, 15000.00, '2026-12-01'),
(102, 2, 'Clothing', 2, 1200.00, '2026-12-02'),
(103, 3, 'Home', 1, 2500.00, '2026-12-03'),
(104, 4, 'Electronics', 3, 8000.00, '2026-12-04'),
(105, 5, 'Books', 2, 450.00, '2026-12-05'),
(106, 1, 'Electronics', 1, 18000.00, '2026-12-06'),
(107, 2, 'Clothing', 4, 900.00, '2026-12-07');

-- 3. Basic SELECT & Filtering (WHERE)
SELECT * FROM orders
WHERE category = 'Electronics';

-- 4. Sorting (ORDER BY)
SELECT order_id, category, quantity, price
FROM orders
ORDER BY price DESC;

-- 5. Aggregation & GROUP BY
SELECT category, COUNT(*) AS total_orders, SUM(quantity * price) AS total_revenue
FROM orders
GROUP BY category
ORDER BY total_revenue DESC;

-- 6. Filtering Aggregated Data (HAVING)
SELECT category, SUM(quantity * price) AS total_revenue
FROM orders
GROUP BY category
HAVING SUM(quantity * price) > 5000;

-- 7. INNER JOIN (Customers + Orders)
SELECT o.order_id, c.customer_name, c.city, o.category, (o.quantity * o.price) AS order_total
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
ORDER BY order_total DESC;
