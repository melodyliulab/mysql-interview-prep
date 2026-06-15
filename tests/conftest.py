"""
conftest.py
-----------
提供数据库连接 fixture。

连接信息通过环境变量传入（在 docker-compose / GitHub Actions
中已经设置好默认值）：
    MYSQL_HOST     默认 127.0.0.1
    MYSQL_PORT     默认 3306
    MYSQL_USER     默认 root
    MYSQL_PASSWORD 默认 example
    MYSQL_DATABASE 默认 interview_db
"""

import os
import pytest
import mysql.connector


@pytest.fixture(scope="session")
def db_config():
    return {
        "host": os.environ.get("MYSQL_HOST", "127.0.0.1"),
        "port": int(os.environ.get("MYSQL_PORT", "3306")),
        "user": os.environ.get("MYSQL_USER", "root"),
        "password": os.environ.get("MYSQL_PASSWORD", "example"),
        "database": os.environ.get("MYSQL_DATABASE", "interview_db"),
    }


@pytest.fixture()
def cursor(db_config):
    """每个测试用例独立的连接 + 游标，测试结束自动关闭。"""
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor(dictionary=True)
    yield cur
    cur.close()
    conn.close()


@pytest.fixture()
def db_connection(db_config):
    """需要手动控制 commit/rollback 的测试（如事务测试）使用此 fixture。"""
    conn = mysql.connector.connect(**db_config)
    yield conn
    conn.rollback()  # 测试结束后回滚，避免污染数据
    conn.close()
