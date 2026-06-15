#!/bin/bash
# ============================================================
# .devcontainer/setup.sh
# 在 Codespace 容器创建后自动执行（postCreateCommand）：
#   1. 安装 MySQL/MariaDB 服务端 + 客户端
#   2. 启动数据库服务
#   3. 设置 root 密码、创建 interview_db 数据库
#   4. 执行 schema + 种子数据
#   5. 安装 Python 依赖
# ============================================================

set -e

echo "==> [1/5] 安装数据库服务端与客户端..."
sudo apt-get update -y
sudo apt-get install -y default-mysql-server default-mysql-client

echo "==> [2/5] 启动数据库服务..."
sudo service mysql start 2>/dev/null || sudo service mariadb start

echo "==> 等待数据库就绪..."
for i in $(seq 1 30); do
    if mysqladmin ping -h127.0.0.1 --silent 2>/dev/null; then
        echo "    数据库已就绪"
        break
    fi
    sleep 1
done

echo "==> [3/5] 设置 root 密码并创建数据库..."
# 全新安装时，root 通过 unix_socket 免密登录（sudo mysql 即可）
sudo mysql -e "
ALTER USER 'root'@'localhost' IDENTIFIED BY 'example';
FLUSH PRIVILEGES;
CREATE DATABASE IF NOT EXISTS interview_db;
"

echo "==> [4/5] 加载表结构与种子数据..."
mysql -uroot -pexample interview_db < schema/01_schema.sql
mysql -uroot -pexample interview_db < schema/02_seed_data.sql

echo "==> [5/5] 安装 Python 依赖..."
pip install --user -r requirements.txt

echo "==> 完成！运行 'pytest tests/ -v' 开始练习。"
