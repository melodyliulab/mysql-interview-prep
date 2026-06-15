"""
test_04_aggregation.py
对应 queries/04_aggregation.sql
"""

from helpers import load_query


def test_revenue_by_category(cursor):
    cursor.execute(load_query("04_aggregation.sql", "revenue_by_category"))
    rows = cursor.fetchall()

    categories = [r["category"] for r in rows]
    # 三个类别都应出现
    assert set(categories) == {"Electronics", "Office", "Stationery"}
    # 验证按 total_revenue 降序排列
    revenues = [float(r["total_revenue"]) for r in rows]
    assert revenues == sorted(revenues, reverse=True)


def test_big_spenders(cursor):
    cursor.execute(load_query("04_aggregation.sql", "big_spenders"))
    rows = cursor.fetchall()

    names = [r["name"] for r in rows]
    # 每个人的消费总额都应该大于 100
    for r in rows:
        assert float(r["total_spent"]) > 100
    # Bob Wang 买了 Mechanical Keyboard(89.99) x2 + Monitor(159.99) -> 明显超过100
    assert "Bob Wang" in names


def test_orders_count_by_status(cursor):
    cursor.execute(load_query("04_aggregation.sql", "orders_count_by_status"))
    rows = cursor.fetchall()

    status_counts = {r["status"]: r["order_count"] for r in rows}
    # 15 笔订单的状态总数应该等于 15
    assert sum(status_counts.values()) == 15
    assert status_counts.get("completed", 0) >= 1
