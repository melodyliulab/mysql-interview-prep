# MySQL 常见面试问题整理

> 这是一份"练习清单"，建议自己先尝试回答，再查阅资料补充，
> 最后用自己的话写一遍 —— 写的过程就是最好的复习。

## 1. 基础概念

<details>
<summary> - [ ] 什么是主键（Primary Key）？和唯一索引（Unique Index）有什么区别？
</summary>
主键是唯一的，不可为空的。唯一索引可以建多个，允许某个是null。
</details>
- [ ] 什么是外键（Foreign Key）？外键约束有什么优缺点？
<details>
<summary> - [ ] VARCHAR 和 CHAR 的区别？
</summary>
VARCHAR 是可变的，用于存储一些不固定长度的列值,比如name. CHAR 是不可变的，经常用于存储一些固定长度的列值。
</details>
<details>
<summary> - [ ] DECIMAL 和 FLOAT/DOUBLE 在存储金额时该选哪个？为什么？</summary>
应该选 DECIMAL, 在存储金额时更加精确。FLOAT/DOUBLE 在存小数时会有精度丢失。
</details>

## 2. JOIN

- [ ] INNER JOIN、LEFT JOIN、RIGHT JOIN、FULL OUTER JOIN 的区别
  （MySQL 不直接支持 FULL OUTER JOIN，如何模拟实现？）
- [ ] 什么是自连接（SELF JOIN）？举一个实际场景的例子
- [ ] JOIN 的执行顺序大致是怎样的？

## 3. 索引

- [ ] B+ 树索引的基本结构，为什么 MySQL 选择 B+ 树而不是 B 树或哈希表？
- [ ] 聚簇索引（Clustered Index）和非聚簇索引的区别
- [ ] 什么是覆盖索引（Covering Index）？
- [ ] 复合索引的"最左前缀原则"是什么？
- [ ] 什么情况下索引会失效？（如：对索引列做函数运算、隐式类型转换、
      LIKE '%xxx' 前缀模糊匹配等）

## 4. 事务与锁

- [ ] ACID 分别代表什么？
- [ ] 四种隔离级别及其分别解决的问题（脏读、不可重复读、幻读）
- [ ] InnoDB 默认隔离级别是什么？它如何用 MVCC 避免幻读？
- [ ] 乐观锁和悲观锁的区别，分别如何实现？
- [ ] 什么是死锁？如何排查和避免？

## 5. 性能优化

- [ ] 如何用 EXPLAIN 分析一条慢查询？关注哪些列？
- [ ] 分页查询 `LIMIT 1000000, 10` 为什么慢？如何优化？
- [ ] 什么是 N+1 查询问题？如何解决？
- [ ] 大表如何做数据归档/分表？

## 6. 设计与建模

- [ ] 数据库范式（1NF/2NF/3NF）分别是什么？什么时候需要反范式化？
- [ ] 如何设计一个"订单-商品"的多对多关系？（联想本项目的 order_items 表）

---

## 我的练习记录

> 每完成一道 `queries/` 中的题目，在这里记录你的思考过程，
> 包括：一开始的思路、遇到的问题、最终方案、还能怎么优化。

### 示例条目

**题目**：找出消费总额超过 100 的客户（04_aggregation.sql / big_spenders）

- 思路：先 JOIN 三张表得到每个订单明细的金额，再按客户分组求和，
  最后用 HAVING 过滤（不能用 WHERE，因为 WHERE 在分组前执行）
- 遇到的问题：一开始忘记加 `c.name` 到 GROUP BY 子句，
  在 ONLY_FULL_GROUP_BY 模式下报错
- 优化思路：如果客户量很大，可以考虑先建一张 `customer_totals` 汇总表
  做增量更新，避免每次都全表聚合
