# 接口自动化测试脚本

基于 `pytest + requests`，覆盖实验室管理系统的登录鉴权、用户管理、设备管理、借还等核心接口，生成 Allure 测试报告。

**当前用例：31 条，全部通过（约 1.8 秒）。**

## 目录结构

```
automation/
├── config.py              # 环境配置（地址、账号、返回码常量）
├── api_client.py          # 公共请求封装 + 断言工具
├── conftest.py            # pytest 夹具：登录 token、鉴权客户端
├── data/
│   └── login_cases.json   # 登录参数化数据（6 组）
├── test_auth.py           # 登录与鉴权测试（9 条）
├── test_user_crud.py      # 用户管理测试（7 条）
├── test_equip_borrow.py   # 设备与借还测试（8 条）
├── test_login_param.py    # 登录参数化（6 条，读 json 数据）
├── test_business_flow.py  # 借还业务场景链（1 条）
├── requirements.txt       # 依赖
└── pytest.ini             # pytest 配置
```

## 用例构成（31 条）

| 文件 | 条数 | 说明 |
|------|------|------|
| test_auth.py | 9 | 登录成功/密码错/用户名空/密码空/用户不存在/SQL 注入/无 token/伪造 token/越权 |
| test_user_crud.py | 7 | 用户增删改查、重复用户名、不存在用户 |
| test_equip_borrow.py | 8 | 设备分页、查询全部、借阅记录、借还接口 |
| test_login_param.py | 6 | **参数化**：读 `data/login_cases.json`，一条代码跑 6 组数据 |
| test_business_flow.py | 1 | **业务场景链**：新增设备→查询→借阅→查借阅→归还→删除 |
| **合计** | **31** | 全部通过，耗时 1.8 秒 |

## 运行步骤

### 1. 前置条件

- 后端服务已启动：`http://localhost:9090`
- 数据库 `lab` 已导入 `sql/lab.sql`
- Python 3.10+

### 2. 安装依赖

```bash
cd automation
pip install -r requirements.txt
```

### 3. 执行测试

```bash
# 全部用例
pytest -v

# 只跑参数化
pytest test_login_param.py -v

# 只跑业务链
pytest test_business_flow.py -v

# 生成 Allure 报告
pytest --alluredir=./allure-results
allure serve ./allure-results
```

### 4. 切换环境

通过环境变量覆盖配置，无需改代码：

```powershell
$env:BASE_URL="http://192.168.1.10:9090"
$env:ADMIN_USERNAME="admin"
$env:ADMIN_PASSWORD="admin"
pytest -v
```

## 设计说明

- **分层**：配置 / 请求封装 / 夹具 / 用例分离，便于维护
- **断言**：既校验 HTTP 状态码，也校验业务 `code`/`msg`，符合项目统一返回规范（错误码在 body 里，HTTP 仍为 200）
- **鉴权**：session 级登录只执行一次，token 全局复用；另留匿名客户端测鉴权拦截
- **参数化**：测试数据写在 `data/login_cases.json`，加用例只改数据不改代码
- **业务场景链**：按用户真实操作顺序串联多个接口，用一条用例覆盖"新增→借用→归还→清理"，并做数据清理避免污染
- **报告**：Allure 按 feature/story 分级展示

## 已发现的接口问题

| 现象 | 说明 |
|------|------|
| 分页返回结构不统一 | `/book/page` 用 PageHelper，数据在 `data.list`；`/equip/page` 用 MyBatis-Plus，数据在 `data.records`。前端/测试需分别兼容，建议统一 |

## 注意事项

- 项目密码为明文比对，测试账号直接填 `admin/admin`
- 创建类用例使用时间戳生成唯一标识，可重复执行不冲突；业务链用例末尾会删除测试设备
- 本脚本执行结果均来自真实运行，未编造
