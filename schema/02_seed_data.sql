-- ============================================================
-- 02_seed_data.sql
-- 示例数据：9 位客户、11 种商品、15 笔订单、23 条订单明细
--
-- 设计说明（练习查询时会用到）：
--   - customer_id = 9 (Ivy Tsai) 从未下单 -> 用于 LEFT JOIN 练习
--   - product_id = 11 (External Hard Drive) 从未被购买 -> 用于子查询练习
--   - customer_id = 1 (Alice Chen) 下了 3 笔订单 -> 用于 HAVING/子查询练习
-- ============================================================

INSERT INTO customers (customer_id, name, email, city, signup_date) VALUES
(1, 'Alice Chen',  'alice@example.com', 'Taipei',    '2023-01-15'),
(2, 'Bob Wang',    'bob@example.com',   'Taichung',  '2023-02-20'),
(3, 'Carol Lin',   'carol@example.com', 'Taipei',    '2023-03-05'),
(4, 'David Wu',    'david@example.com', 'Kaohsiung', '2023-03-22'),
(5, 'Emma Hsu',    'emma@example.com',  'Taipei',    '2023-04-10'),
(6, 'Frank Liu',   'frank@example.com', 'Tainan',    '2023-05-01'),
(7, 'Grace Yang',  'grace@example.com', 'Taichung',  '2023-05-18'),
(8, 'Henry Chang', 'henry@example.com', 'Taipei',    '2023-06-30'),
(9, 'Ivy Tsai',    'ivy@example.com',   'Taipei',    '2023-07-20');

INSERT INTO products (product_id, name, category, price, stock_quantity) VALUES
(1,  'Wireless Mouse',      'Electronics', 19.99,  150),
(2,  'Mechanical Keyboard', 'Electronics', 89.99,   80),
(3,  'USB-C Cable',         'Electronics',  9.99,  300),
(4,  'Laptop Stand',        'Office',      29.99,   60),
(5,  'Desk Lamp',           'Office',      24.99,   45),
(6,  'Notebook',            'Stationery',   3.99,  500),
(7,  'Pen Set',             'Stationery',   7.99,  200),
(8,  'Monitor 24in',        'Electronics', 159.99,  30),
(9,  'Webcam HD',           'Electronics',  49.99,  70),
(10, 'Office Chair',        'Office',      129.99,  20),
(11, 'External Hard Drive', 'Electronics',  79.99,  25);

INSERT INTO orders (order_id, customer_id, order_date, status) VALUES
(1,  1, '2023-06-01', 'completed'),
(2,  2, '2023-06-03', 'completed'),
(3,  1, '2023-06-10', 'completed'),
(4,  3, '2023-06-12', 'shipped'),
(5,  4, '2023-06-15', 'completed'),
(6,  5, '2023-06-18', 'pending'),
(7,  2, '2023-06-20', 'completed'),
(8,  6, '2023-06-22', 'cancelled'),
(9,  1, '2023-07-01', 'completed'),
(10, 7, '2023-07-03', 'shipped'),
(11, 3, '2023-07-05', 'completed'),
(12, 8, '2023-07-08', 'pending'),
(13, 5, '2023-07-10', 'completed'),
(14, 4, '2023-07-12', 'completed'),
(15, 2, '2023-07-15', 'shipped');

INSERT INTO order_items (order_item_id, order_id, product_id, quantity, unit_price) VALUES
(1,  1,  1, 2, 19.99),
(2,  1,  3, 1,  9.99),
(3,  2,  2, 1, 89.99),
(4,  3,  6, 5,  3.99),
(5,  3,  7, 2,  7.99),
(6,  4,  8, 1, 159.99),
(7,  4,  9, 1,  49.99),
(8,  5, 10, 1, 129.99),
(9,  6,  5, 2,  24.99),
(10, 7,  4, 1,  29.99),
(11, 7,  1, 1,  19.99),
(12, 8,  3, 3,   9.99),
(13, 9,  2, 1,  89.99),
(14, 9,  8, 1, 159.99),
(15, 10, 6, 10,  3.99),
(16, 11, 9, 2,  49.99),
(17, 12, 7, 3,   7.99),
(18, 12, 6, 3,   3.99),
(19, 13, 10, 1, 129.99),
(20, 13, 5, 1,  24.99),
(21, 14, 1, 3,  19.99),
(22, 15, 8, 2, 159.99),
(23, 15, 3, 2,   9.99);
