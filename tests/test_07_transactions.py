"""
test_07_transactions.py
对应 queries/07_transactions.sql

演示两种模式：
  1. ROLLBACK：修改后回滚，数据应恢复原状
  2. COMMIT：修改后提交，再用第二个事务手动清理（保持数据集稳定）
"""


def test_rollback_restores_original_stock(db_connection):
    """演示 ROLLBACK：库存扣减后回滚，数据应该恢复原值。"""
    cur = db_connection.cursor(dictionary=True)

    cur.execute("SELECT stock_quantity FROM products WHERE product_id = 10")
    original_stock = cur.fetchone()["stock_quantity"]

    # 模拟一次会导致库存为负的扣减（应该被回滚）
    cur.execute(
        "UPDATE products SET stock_quantity = stock_quantity - 9999 WHERE product_id = 10"
    )
    cur.execute("SELECT stock_quantity FROM products WHERE product_id = 10")
    updated_stock = cur.fetchone()["stock_quantity"]
    assert updated_stock == original_stock - 9999  # 修改已生效（在事务内可见）

    db_connection.rollback()

    cur.execute("SELECT stock_quantity FROM products WHERE product_id = 10")
    restored_stock = cur.fetchone()["stock_quantity"]
    assert restored_stock == original_stock  # 回滚后恢复原值


def test_commit_persists_order_then_cleanup(db_connection):
    """演示 COMMIT：下单 + 扣库存一起提交，最后手动清理恢复数据集。"""
    cur = db_connection.cursor(dictionary=True)

    cur.execute("SELECT stock_quantity FROM products WHERE product_id = 1")
    original_stock = cur.fetchone()["stock_quantity"]

    # --- 事务开始：下单并扣库存 ---
    cur.execute(
        "INSERT INTO orders (customer_id, order_date, status) "
        "VALUES (1, CURDATE(), 'pending')"
    )
    new_order_id = cur.lastrowid

    cur.execute(
        "INSERT INTO order_items (order_id, product_id, quantity, unit_price) "
        "VALUES (%s, 1, 1, 19.99)",
        (new_order_id,),
    )
    cur.execute(
        "UPDATE products SET stock_quantity = stock_quantity - 1 WHERE product_id = 1"
    )
    db_connection.commit()
    # --- 事务提交完成 ---

    cur.execute("SELECT stock_quantity FROM products WHERE product_id = 1")
    new_stock = cur.fetchone()["stock_quantity"]
    assert new_stock == original_stock - 1

    # --- 清理：恢复数据集到测试前的状态（用第二个事务） ---
    cur.execute("DELETE FROM order_items WHERE order_id = %s", (new_order_id,))
    cur.execute("DELETE FROM orders WHERE order_id = %s", (new_order_id,))
    cur.execute(
        "UPDATE products SET stock_quantity = stock_quantity + 1 WHERE product_id = 1"
    )
    db_connection.commit()

    cur.execute("SELECT stock_quantity FROM products WHERE product_id = 1")
    final_stock = cur.fetchone()["stock_quantity"]
    assert final_stock == original_stock
