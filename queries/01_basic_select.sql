-- ============================================================
-- 01_basic_select.sql — SELECT / WHERE / ORDER BY / LIMIT
-- ============================================================

-- @name: taipei_customers
-- 题目：找出所有居住在 Taipei 的客户，按注册时间排序
SELECT customer_id, name, signup_date
FROM customers
WHERE city = 'Taipei'
ORDER BY signup_date ASC;


-- @name: top3_expensive_products
-- 题目：找出价格最高的 3 个商品
SELECT product_id, name, price
FROM products
ORDER BY price DESC
LIMIT 3;


-- @name: pending_or_cancelled_orders
-- 题目：找出所有状态为 pending 或 cancelled 的订单
SELECT order_id, customer_id, order_date, status
FROM orders
WHERE status IN ('pending', 'cancelled')
ORDER BY order_date;
