"""
test_03_subqueries.py
对应 queries/03_subqueries.sql
"""

from helpers import load_query


def test_customers_with_multiple_orders(cursor):
    cursor.execute(load_query("03_subqueries.sql", "customers_with_multiple_orders"))
    rows = cursor.fetchall()

    names = {r["name"] for r in rows}
    # 数据集中：Alice(1) 下了 3 笔订单，customer 2 下了 3 笔订单
    assert "Alice Chen" in names
    assert "Bob Wang" in names
    # 其余客户下单 <= 2 次，不应出现
    assert "Ivy Tsai" not in names


def test_never_ordered_products(cursor):
    cursor.execute(load_query("03_subqueries.sql", "never_ordered_products"))
    rows = cursor.fetchall()

    assert len(rows) == 1
    assert rows[0]["name"] == "External Hard Drive"


def test_products_above_average_price(cursor):
    cursor.execute(load_query("03_subqueries.sql", "products_above_average_price"))
    rows = cursor.fetchall()

    # 价格最高的几个商品应包含 Monitor 和 Office Chair
    names = [r["name"] for r in rows]
    assert "Monitor 24in" in names
    assert "Office Chair" in names
    # 低价商品（如 Notebook 3.99）不应出现
    assert "Notebook" not in names
