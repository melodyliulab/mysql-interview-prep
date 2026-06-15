-- ============================================================
-- 03_subqueries.sql — 子查询（标量子查询 / IN / 相关子查询）
-- ============================================================

-- @name: customers_with_multiple_orders
-- 题目：找出下单次数超过 2 次的客户（子查询 + COUNT）
SELECT customer_id, name
FROM customers
WHERE customer_id IN (
    SELECT customer_id
    FROM orders
    GROUP BY customer_id
    HAVING COUNT(*) > 2
);


-- @name: never_ordered_products
-- 题目：找出从未被购买过的商品（NOT IN 子查询）
SELECT product_id, name
FROM products
WHERE product_id NOT IN (
    SELECT DISTINCT product_id FROM order_items
);


-- @name: products_above_average_price
-- 题目：找出价格高于所有商品平均价格的商品（标量子查询）
SELECT product_id, name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC;
