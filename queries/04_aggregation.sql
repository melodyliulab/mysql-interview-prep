-- ============================================================
-- 04_aggregation.sql — GROUP BY / HAVING / 聚合函数
-- ============================================================

-- @name: revenue_by_category
-- 题目：统计每个商品类别的总销售额，按销售额降序排列
SELECT
    p.category,
    SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM order_items oi
INNER JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;


-- @name: big_spenders
-- 题目：找出消费总额超过 100 的客户（GROUP BY + HAVING）
SELECT
    c.customer_id,
    c.name,
    SUM(oi.quantity * oi.unit_price) AS total_spent
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.name
HAVING SUM(oi.quantity * oi.unit_price) > 100
ORDER BY total_spent DESC;


-- @name: orders_count_by_status
-- 题目：统计每种订单状态的数量
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY order_count DESC;
