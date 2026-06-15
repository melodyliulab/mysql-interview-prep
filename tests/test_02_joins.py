"""
test_02_joins.py
对应 queries/02_joins.sql
"""

from helpers import load_query


def test_orders_with_customer_name(cursor):
    cursor.execute(load_query("02_joins.sql", "orders_with_customer_name"))
    rows = cursor.fetchall()

    # 共 15 笔订单
    assert len(rows) == 15
    # 第一笔订单属于 Alice Chen
    first = rows[0]
    assert first["order_id"] == 1
    assert first["customer_name"] == "Alice Chen"


def test_customers_without_orders(cursor):
    cursor.execute(load_query("02_joins.sql", "customers_without_orders"))
    rows = cursor.fetchall()

    # 只有 Ivy Tsai (customer_id = 9) 从未下单
    assert len(rows) == 1
    assert rows[0]["name"] == "Ivy Tsai"


def test_order_items_detail(cursor):
    cursor.execute(load_query("02_joins.sql", "order_items_detail"))
    rows = cursor.fetchall()

    # 订单 1 包含 2 个商品：Wireless Mouse x2, USB-C Cable x1
    assert len(rows) == 2

    mouse_row = next(r for r in rows if r["product_name"] == "Wireless Mouse")
    assert mouse_row["quantity"] == 2
    assert float(mouse_row["subtotal"]) == 39.98

    cable_row = next(r for r in rows if r["product_name"] == "USB-C Cable")
    assert cable_row["quantity"] == 1
    assert float(cable_row["subtotal"]) == 9.99
