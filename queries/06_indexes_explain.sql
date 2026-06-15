-- ============================================================
-- 06_indexes_explain.sql — 索引与执行计划分析
--
-- 这些语句不返回固定的数据结果集，所以不会被 pytest 做
-- 精确值断言；测试只确认它们能正常执行。
-- 建议在 Codespaces 终端里手动运行，观察 EXPLAIN 输出，
-- 并把你的分析记录写到 interview_notes/execution_plan_analysis.md
-- ============================================================

-- @name: explain_before_index
-- 题目：在没有索引的情况下，分析按 customer_id 查询订单的执行计划
-- 提示：观察 type 列是不是 ALL（全表扫描）
EXPLAIN
SELECT * FROM orders WHERE customer_id = 1;


-- @name: create_index_on_orders
-- 题目：在 orders.customer_id 上创建索引
CREATE INDEX idx_orders_customer_id ON orders(customer_id);


-- @name: explain_after_index
-- 题目：再次执行 EXPLAIN，对比 type / key / rows 列的变化
-- 提示：理想情况下 type 应变为 ref，key 应显示刚创建的索引名
EXPLAIN
SELECT * FROM orders WHERE customer_id = 1;


-- @name: composite_index_example
-- 题目：为常见的"按客户查某状态订单"场景创建复合索引
-- 思考：复合索引的字段顺序为什么重要？
CREATE INDEX idx_orders_customer_status ON orders(customer_id, status);

EXPLAIN
SELECT * FROM orders WHERE customer_id = 1 AND status = 'completed';
