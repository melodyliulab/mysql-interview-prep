-- ============================================================
-- 02_joins.sql — INNER JOIN / LEFT JOIN
-- ============================================================

-- @name: orders_with_customer_name
-- 题目：列出每笔订单及其所属客户的姓名（INNER JOIN）
SELECT o.order_id, c.name AS customer_name, o.order_date, o.status
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
ORDER BY o.order_id;


-- @name: customers_without_orders
-- 题目：找出从未下过订单的客户（LEFT JOIN + IS NULL）
SELECT c.customer_id, c.name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;


-- @name: order_items_detail
-- 题目：列出订单 #1 中每个商品的名称、数量、单价、小计（多表 JOIN）
SELECT
    oi.order_id,
    p.name AS product_name,
    oi.quantity,
    oi.unit_price,
    oi.quantity * oi.unit_price AS subtotal
FROM order_items oi
INNER JOIN products p ON oi.product_id = p.product_id
WHERE oi.order_id = 1
ORDER BY oi.order_item_id;
