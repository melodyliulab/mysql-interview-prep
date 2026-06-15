# 执行计划分析记录

> 对应 `queries/06_indexes_explain.sql`。
> 建议在 Codespaces 终端中用 `mysql` 命令行手动执行下面的步骤，
> 把真实的 EXPLAIN 输出粘贴到这里，并写下你的解读。

## 步骤 1：未建索引时的 EXPLAIN

```sql
EXPLAIN SELECT * FROM orders WHERE customer_id = 1;
```

粘贴你的输出（表格形式）：

```
| id | select_type | table  | type | key  | rows | Extra |
|----|-------------|--------|------|------|------|-------|
|    |             |        |      |      |      |       |
```

**解读**：
- `type` 是 `ALL` 吗？这意味着什么？
- `rows` 大约是多少？这是 MySQL 预估需要扫描的行数

## 步骤 2：创建索引后的 EXPLAIN

```sql
CREATE INDEX idx_orders_customer_id ON orders(customer_id);
EXPLAIN SELECT * FROM orders WHERE customer_id = 1;
```

粘贴你的输出：

```
| id | select_type | table  | type | key  | rows | Extra |
|----|-------------|--------|------|------|------|-------|
|    |             |        |      |      |      |       |
```

**解读**：
- `type` 变成了什么？（ref / range / const ...）
- `key` 列显示的是哪个索引名？
- `rows` 是否明显减少？

## 步骤 3：复合索引与最左前缀原则

```sql
CREATE INDEX idx_orders_customer_status ON orders(customer_id, status);

-- 能用到复合索引：
EXPLAIN SELECT * FROM orders WHERE customer_id = 1 AND status = 'completed';

-- 只用 status 查询，能用到这个复合索引吗？为什么？
EXPLAIN SELECT * FROM orders WHERE status = 'completed';
```

**思考题**：
1. 为什么第二条查询通常无法使用 `idx_orders_customer_status`？
2. 如果业务中"只按 status 查询"也很常见，应该如何设计索引？
   （提示：可以考虑额外建一个单列索引，或调整复合索引的列顺序）

## 我的总结

> 用自己的话总结：索引是如何加速查询的？建索引有什么代价？
> （写库的开销、磁盘空间、维护成本）
