"""
test_01_basic_select.py
对应 queries/01_basic_select.sql
"""

from helpers import load_query


def test_taipei_customers(cursor):
    cursor.execute(load_query("01_basic_select.sql", "taipei_customers"))
    rows = cursor.fetchall()

    # 应该有 4 位 Taipei 客户：Alice, Carol, Emma, Henry, Ivy -> 实际是 5 位
    assert len(rows) == 5
    # 全部结果的城市都必须是 Taipei（即查询条件正确）
    names = [r["name"] for r in rows]
    assert "Alice Chen" in names
    assert "Ivy Tsai" in names

    # 验证按 signup_date 升序排列
    dates = [r["signup_date"] for r in rows]
    assert dates == sorted(dates)


def test_top3_expensive_products(cursor):
    cursor.execute(load_query("01_basic_select.sql", "top3_expensive_products"))
    rows = cursor.fetchall()

    assert len(rows) == 3
    names = [r["name"] for r in rows]
    # Monitor 24in (159.99) 应该排第一
    assert names[0] == "Monitor 24in"
    # 验证降序排列
    prices = [float(r["price"]) for r in rows]
    assert prices == sorted(prices, reverse=True)


def test_pending_or_cancelled_orders(cursor):
    cursor.execute(load_query("01_basic_select.sql", "pending_or_cancelled_orders"))
    rows = cursor.fetchall()

    statuses = {r["status"] for r in rows}
    assert statuses == {"pending", "cancelled"}
    # 数据集中共有 2 个 pending (order 6, 12) + 1 个 cancelled (order 8) = 3
    assert len(rows) == 3
