-- 1. Total number of customers
SELECT COUNT(*) AS total_customers FROM customers;

-- 2. Total orders per customer
SELECT c.customer_id, COUNT(o.order_id) AS total_orders
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id
LIMIT 10;

-- 3. Revenue per order
SELECT oi.order_id, SUM(oi.price + oi.shipping_charges) AS revenue
FROM order_items oi
GROUP BY oi.order_id
LIMIT 10;

-- 4. Top 5 best-selling products
SELECT p.product_category_name, COUNT(oi.product_id) AS total_sold
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_sold DESC
LIMIT 5;

-- 5. Payment method usage
SELECT payment_type, COUNT(*) AS usage_count
FROM payments
GROUP BY payment_type;

-- 6. Orders by month
SELECT strftime('%Y-%m', order_purchase_timestamp) AS order_month, COUNT(*) AS total_orders
FROM orders
GROUP BY order_month
ORDER BY order_month;
