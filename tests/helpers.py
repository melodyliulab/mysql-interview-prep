"""
helpers.py
----------
用于解析 queries/*.sql 文件中以 `-- @name: xxx` 标记的查询块。

每个查询块格式：
    -- @name: query_name
    -- 题目：...
    SELECT ...
    (以分号结尾，直到下一个 -- @name: 或文件结尾)

测试文件通过 load_query("02_joins.sql", "orders_with_customer_name")
来取出对应的 SQL 字符串。
"""

import os
import re

QUERIES_DIR = os.path.join(os.path.dirname(__file__), "..", "queries")


def load_query(filename: str, name: str) -> str:
    """从指定的 .sql 文件中提取标记为 @name: <name> 的查询语句。"""
    path = os.path.join(QUERIES_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 按 "-- @name: xxx" 切分文件
    pattern = re.compile(r"--\s*@name:\s*(\w+)\s*\n(.*?)(?=(?:--\s*@name:)|\Z)", re.S)
    for match in pattern.finditer(content):
        block_name, sql_block = match.group(1), match.group(2)
        if block_name == name:
            # 去掉块内的注释行（以 -- 开头），保留 SQL 语句本身
            lines = [
                line for line in sql_block.splitlines()
                if not line.strip().startswith("--")
            ]
            sql = "\n".join(lines).strip()
            # 去掉末尾的分号（mysql-connector 不需要）
            return sql.rstrip(";").strip()

    raise ValueError(f"Query '{name}' not found in {filename}")
