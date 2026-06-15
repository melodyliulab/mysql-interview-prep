"""
test_06_indexes_explain.py
对应 queries/06_indexes_explain.sql

EXPLAIN 的输出会随 MySQL 版本变化，所以这里不做精确值断言，
只验证：
  1. EXPLAIN 能正常执行并返回包含关键列的结果
  2. 索引创建语句能成功执行（重复执行时优雅处理）

更深入的分析（type / key / rows 列的变化）建议手动在
Codespaces 终端运行，并记录到
interview_notes/execution_plan_analysis.md
"""

import mysql.connector
import pytest


def test_explain_returns_plan(cursor):
    cursor.execute("EXPLAIN SELECT * FROM orders WHERE customer_id = 1")
    rows = cursor.fetchall()

    assert len(rows) >= 1
    row = rows[0]
    # EXPLAIN 输出必须包含这些核心列
    for col in ("table", "type", "key"):
        assert col in row


def test_create_index_on_orders(db_connection):
    cur = db_connection.cursor()
    try:
        cur.execute("CREATE INDEX idx_orders_customer_id ON orders(customer_id)")
        db_connection.commit()
    except mysql.connector.errors.ProgrammingError as e:
        # 1061 = Duplicate key name（索引已存在，说明之前已经创建过，跳过即可）
        if e.errno != 1061:
            raise

    # 验证索引确实存在
    cur.execute("SHOW INDEX FROM orders WHERE Key_name = 'idx_orders_customer_id'")
    assert len(cur.fetchall()) >= 1


def test_composite_index_changes_explain_plan(db_connection):
    cur = db_connection.cursor(dictionary=True)
    try:
        cur.execute(
            "CREATE INDEX idx_orders_customer_status ON orders(customer_id, status)"
        )
        db_connection.commit()
    except mysql.connector.errors.ProgrammingError as e:
        if e.errno != 1061:
            raise

    cur.execute(
        "EXPLAIN SELECT * FROM orders WHERE customer_id = 1 AND status = 'completed'"
    )
    row = cur.fetchall()[0]
    # 有了复合索引后，查询应该能用到索引（key 不为 NULL）
    assert row["key"] is not None
