# MySQL 面试准备项目

一个基于 **GitHub Codespaces + Docker + GitHub Actions** 的 MySQL 练习仓库，
无需在本地安装任何数据库，打开浏览器即可开始练习。

本项目模拟一个简化的电商数据库（客户、商品、订单、订单明细），
涵盖面试中最常被问到的 SQL 主题：基础查询、JOIN、子查询、聚合分组、
窗口函数、索引与执行计划、事务。

---

## 目录结构

```
mysql-interview-prep/
├── .devcontainer/
│   └── devcontainer.json      # Codespaces 配置：自动起 MySQL + Python 环境
├── docker-compose.yml          # MySQL 8.0 容器定义 + 自动初始化数据
├── schema/
│   ├── 01_schema.sql           # 建表语句
│   └── 02_seed_data.sql        # 示例数据
├── queries/
│   ├── 01_basic_select.sql     # SELECT / WHERE / ORDER BY / LIMIT
│   ├── 02_joins.sql            # INNER / LEFT JOIN
│   ├── 03_subqueries.sql       # 子查询
│   ├── 04_aggregation.sql      # GROUP BY / HAVING
│   ├── 05_window_functions.sql # 窗口函数 (RANK, ROW_NUMBER, SUM OVER)
│   ├── 06_indexes_explain.sql  # 索引与 EXPLAIN
│   └── 07_transactions.sql     # 事务 / ACID
├── tests/                       # pytest 测试 = 每道题的"答案验证"
│   ├── conftest.py
│   ├── helpers.py
│   └── test_*.py
├── interview_notes/
│   ├── common_questions.md     # 常见面试问题清单（自己填写答案）
│   └── execution_plan_analysis.md
└── .github/workflows/ci.yml    # 推送代码后自动跑全套测试
```

---

## 怎么开始？

### 方式一：GitHub Codespaces（推荐，零配置）

1. 在 GitHub 仓库页面点击绿色 **Code** 按钮 → **Codespaces** → **Create codespace on main**
2. 容器创建后会自动执行 `.devcontainer/setup.sh`：
   - 安装 MySQL/MariaDB 服务端 + 客户端
   - 启动数据库服务
   - 建表 + 灌入种子数据
   - 安装 Python 依赖

   首次构建约需 1-3 分钟，可以在终端看到安装过程的输出。

3. 构建完成后，验证数据库：

   ```bash
   mysql -uroot -pexample interview_db -e "SHOW TABLES;"
   ```

4. 开始写/改查询，运行测试验证：

   ```bash
   pytest tests/ -v
   ```

   （`tests/conftest.py` 默认连接 `127.0.0.1:3306`，无需额外设置环境变量）

> **如果重新打开一个之前创建的 Codespace**，数据库服务可能需要重新启动
> （`postStartCommand` 会自动尝试启动，一般不需要手动操作）。
> 如果 `mysql` 命令连不上，手动执行：
> ```bash
> sudo service mysql start || sudo service mariadb start
> ```

### 方式二：本地 + Docker（可选）

```bash
docker compose up -d
pip install -r requirements.txt
pytest tests/ -v
```

---

## 怎么练习？

1. 打开 `queries/0X_xxx.sql`，每个文件里有若干道题（以 `-- @name:` 标记），
   每道题都有"题目描述"注释
2. **先自己写 SQL**，不要直接看答案
3. 写完后运行对应测试验证是否正确：

   ```bash
   pytest tests/test_02_joins.py -v
   ```

4. 测试通过 ✅ 说明逻辑正确；测试失败 ❌ 时，pytest 会告诉你期望值和实际值的差异，
   据此调试你的 SQL
5. 把你的思考过程（为什么这样写、遇到什么坑、还能怎么优化）记录到
   `interview_notes/common_questions.md`

---

## CI 自动化是怎么运作的？

每次 `git push` 到 `main` 分支，或提交 Pull Request 时，
`.github/workflows/ci.yml` 会自动：

1. 启动一个 MySQL 8.0 容器（GitHub Actions service container）
2. 执行 `schema/01_schema.sql` 和 `schema/02_seed_data.sql` 建表灌数据
3. 运行 `pytest tests/ -v`，所有题目的查询都会被自动验证一遍

在 GitHub 仓库的 **Actions** 标签下可以看到每次运行的结果 —— 这本身也是
"持续集成/测试自动化"的真实案例，可以在面试时展示。

---

## 面试时如何展示这个项目？

- **测试工程师方向**：重点讲 `tests/` 的设计 —— 如何用 pytest 把 SQL 查询的
  正确性变成可重复执行的自动化测试，以及 CI 流水线如何在每次代码变更时
  自动验证
- **TPM/PM 方向**：可以讲项目结构设计的思路、如何用 README 让其他人
  快速上手（这本身就是文档/流程设计能力的体现）
- **通用**：能现场打开 Codespaces，实时改一道 SQL 题、跑测试看结果，
  比纯口头描述更有说服力

---

## 后续可以扩展的方向

- [ ] 增加更多复杂查询（多层子查询、CTE / WITH 语句、递归查询）
- [ ] 增加慢查询案例 + 优化前后的 EXPLAIN 对比文档
- [ ] 增加数据校验测试（如：所有 order_items 的 product_id 必须存在于 products 表）
- [ ] 用 GitHub Actions 的 matrix 测试同时验证 MySQL 5.7 和 8.0 的兼容性
