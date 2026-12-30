-- name: Headline KPIs
SELECT ROUND(SUM(revenue), 2) AS total_revenue,
       COUNT(DISTINCT order_id) AS total_orders,
       SUM(quantity) AS pizzas_sold,
       ROUND(SUM(revenue) / COUNT(DISTINCT order_id), 2) AS avg_order_value
FROM sales;

-- name: Top 5 pizzas by quantity
SELECT pizza, SUM(quantity) AS sold FROM sales
GROUP BY pizza ORDER BY sold DESC LIMIT 5;

-- name: Bottom 5 pizzas by quantity
SELECT pizza, SUM(quantity) AS sold FROM sales
GROUP BY pizza ORDER BY sold ASC LIMIT 5;

-- name: Revenue share by category
SELECT category, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(100.0 * SUM(revenue) / SUM(SUM(revenue)) OVER (), 2) AS pct
FROM sales GROUP BY category ORDER BY revenue DESC;

-- name: Sales by size
SELECT size, SUM(quantity) AS sold, ROUND(SUM(revenue), 2) AS revenue
FROM sales GROUP BY size ORDER BY revenue DESC;

-- name: Monthly trend
SELECT month, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(revenue), 2) AS revenue
FROM sales GROUP BY month ORDER BY month;

-- name: Peak hours
SELECT hour, COUNT(DISTINCT order_id) AS orders FROM sales
GROUP BY hour ORDER BY orders DESC;
