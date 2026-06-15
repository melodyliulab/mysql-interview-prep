-- ============================================================
-- 07_transactions.sql — 事务、ACID、隔离级别
--
-- 这些语句修改数据，pytest 中会在测试结束后回滚，
-- 不影响其他测试的数据状态。
-- ============================================================

-- @name: successful_transaction
-- 题目：模拟"下单并扣减库存"的事务（成功提交）
-- 场景：客户 1 购买 1 个 Wireless Mouse (product_id = 1)
START TRANSACTION;

INSERT INTO orders (customer_id, order_date, status)
VALUES (1, CURDATE(), 'pending');

SET @new_order_id = LAST_INSERT_ID();

INSERT INTO order_items (order_id, product_id, quantity, unit_price)
VALUES (@new_order_id, 1, 1, 19.99);

UPDATE products
SET stock_quantity = stock_quantity - 1
WHERE product_id = 1;

COMMIT;


-- @name: rollback_on_insufficient_stock
-- 题目：模拟"库存不足时回滚事务"
-- 场景：尝试购买超过库存数量的商品（office chair 库存仅 20）
START TRANSACTION;

UPDATE products
SET stock_quantity = stock_quantity - 9999
WHERE product_id = 10;

-- 检查库存是否变为负数；如果是，回滚整个事务
-- （在应用代码中通常用 IF 判断后决定 COMMIT 还是 ROLLBACK，
--  这里直接演示 ROLLBACK 的写法）
ROLLBACK;


-- ============================================================
-- 面试要点（写进你的笔记里）：
-- 1. ACID 分别代表什么？为什么事务需要这些特性？
-- 2. 四种隔离级别（READ UNCOMMITTED / READ COMMITTED /
--    REPEATABLE READ / SERIALIZABLE）分别解决什么问题？
-- 3. MySQL InnoDB 默认隔离级别是什么？它如何避免幻读？
-- 4. 什么是死锁？举一个会产生死锁的例子。
-- ============================================================
