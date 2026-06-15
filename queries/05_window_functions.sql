-- ============================================================
-- 05_window_functions.sql — 窗口函数（MySQL 8.0+）
-- ============================================================

-- @name: rank_customers_by_spending
-- 题目：按消费总额对客户进行排名（RANK）
SELECT
    c.customer_id,
    c.name,
    SUM(oi.quantity * oi.unit_price) AS total_spent,
    RANK() OVER (ORDER BY SUM(oi.quantity * oi.unit_price) DESC) AS spending_rank
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.name
ORDER BY spending_rank;


-- @name: latest_order_per_customer
-- 题目：找出每位客户最近一笔订单（ROW_NUMBER + 子查询）
SELECT customer_id, order_id, order_date, status
FROM (
    SELECT
        customer_id,
        order_id,
        order_date,
        status,
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
    FROM orders
) ranked
WHERE rn = 1
ORDER BY customer_id;


-- @name: running_total_revenue
-- 题目：按订单日期计算累计销售额（SUM() OVER 滑动累计）
SELECT
    o.order_date,
    SUM(oi.quantity * oi.unit_price) AS daily_revenue,
    SUM(SUM(oi.quantity * oi.unit_price)) OVER (ORDER BY o.order_date) AS running_total
FROM orders o
INNER JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_date
ORDER BY o.order_date;
