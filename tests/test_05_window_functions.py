"""
test_05_window_functions.py
对应 queries/05_window_functions.sql

注意：窗口函数需要 MySQL 8.0+
"""

from helpers import load_query


def test_rank_customers_by_spending(cursor):
    cursor.execute(load_query("05_window_functions.sql", "rank_customers_by_spending"))
    rows = cursor.fetchall()

    # 排名第一的客户消费应该最高，且 spending_rank == 1
    assert rows[0]["spending_rank"] == 1
    spendings = [float(r["total_spent"]) for r in rows]
    assert spendings == sorted(spendings, reverse=True)


def test_latest_order_per_customer(cursor):
    cursor.execute(load_query("05_window_functions.sql", "latest_order_per_customer"))
    rows = cursor.fetchall()

    # 每个有过订单的客户应该只出现一次
    customer_ids = [r["customer_id"] for r in rows]
    assert len(customer_ids) == len(set(customer_ids))

    # Alice (customer_id=1) 的最近订单应该是 order 9 (2023-07-01)
    alice_row = next(r for r in rows if r["customer_id"] == 1)
    assert alice_row["order_id"] == 9


def test_running_total_revenue(cursor):
    cursor.execute(load_query("05_window_functions.sql", "running_total_revenue"))
    rows = cursor.fetchall()

    assert len(rows) > 0
    # running_total 应该是单调不减的
    running_totals = [float(r["running_total"]) for r in rows]
    assert running_totals == sorted(running_totals)
    # 最后一行的 running_total 应该等于所有 daily_revenue 之和
    total_daily = sum(float(r["daily_revenue"]) for r in rows)
    assert abs(running_totals[-1] - total_daily) < 0.01
