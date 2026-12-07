# 软件测试作品集 · 实验室管理系统

> 一个完整的软件测试实践项目：针对「实验室管理系统」（SpringBoot + Vue 前后端分离）完成
> **测试点设计 → 功能测试用例 → 功能执行 → 缺陷管理 → 接口自动化 → UI 自动化 → 测试报告** 全流程。

## 一、测试成果总览

| 产出 | 数量 | 状态 |
|------|------|------|
| 功能测试点（XMind） | 4 大业务流 + 9 模块 | ✅ 已完成 |
| 功能测试用例 | **129 条**（9 模块，8 要素 + 实际结果列） | ✅ 已设计，核心 36 条已执行并回填 |
| 缺陷 | **18 个**（严重 7 / 一般 6 / 轻微 5） | ✅ 已记录 |
| 接口测试用例 | **27 条**（10 要素 + 关联缺陷列） | ✅ 已全部执行：通过 17 条、不通过 10 条（不通过项均对应已登记缺陷） |
| 接口自动化 | **31 条**（含 6 条参数化 + 1 条业务链） | ✅ 全部通过（1.8 秒） |
| UI 自动化 | **33 条** | ✅ 28 通过 + 5 缺陷自动复现（64 秒） |
| 性能测试 | **2 接口 × 3 档并发 = 6 组压测** | ✅ 已完成，0 错误 |
| 测试报告 | 功能/接口/UI/性能 各 1 份 | ✅ 已完成 |

## 二、项目简介

| 项目 | 说明 |
|------|------|
| 被测系统 | 测绘与地理信息学院实验室管理系统（设备分类 / 设备入库 / 借还 / 报修 / 公告 / 文件） |
| 系统架构 | SpringBoot 2.6 + Vue2 + MyBatisPlus + MySQL 8.0 + JWT + Swagger |
| 我的角色 | 独立完成测试点设计、用例设计、功能执行、缺陷管理、接口与 UI 自动化、测试报告 |

## 三、测试工作内容

- **测试点设计**：用 XMind 梳理 4 条业务主流程（设备借还、报修审核、分类管理）+ 9 个单模块测试点，区分"业务功能 / 单模块 / 非功能"
- **测试用例设计**：按 8 要素结构（编号/标题/模块/优先级/预置条件/步骤/数据/预期）编写 **129 条**用例，用等价类、边界值、场景法、错误推测法；9 个模块独立成表
- **功能测试执行**：人工执行核心模块用例，对照预期与实际，记录真实结果；36 条重点用例已手工执行并回填「实际结果」列，累计发现 18 个缺陷（设备添加 8 / 设备分类 2 / 借阅 2 / 登录鉴权 3 / 图片上传 1 / 设备删除 1 / 搜索 1）
- **缺陷管理**：按"编号/模块/标题/严重程度/优先级/预置条件/重现步骤/测试数据/预期/实际/缺陷类型/根因"规范记录；查源码定位根因
- **接口自动化**：`pytest + requests`，fixture 管理 token，31 条全部通过（含参数化 6 条、业务场景链 1 条），Allure 报告
- **UI 自动化**：`Selenium + pytest + Allure + PO 模式`，覆盖 9 个页面 33 条；含数据驱动、业务端到端、已知缺陷固化
- **测试报告**：汇总范围、环境、策略、执行统计、缺陷明细、质量评估与改进建议

## 四、技术栈

| 类别 | 技术 |
|------|------|
| 被测系统 | SpringBoot、Vue2、MyBatisPlus、MySQL 8.0、JWT、Swagger |
| 功能测试 | 黑盒测试、等价类/边界值/场景法、XMind 测试点设计 |
| 接口测试 | Postman（调试）、pytest + requests、Allure |
| UI 自动化 | Selenium 4、PO 模式、显式等待、数据驱动、xfail 缺陷固化 |
| 数据校验 | MySQL SQL 查询（校验数据落库/库存一致性） |
| 缺陷管理 | Excel 缺陷清单（禅道流程等价） |
| 性能测试 | Apache JMeter 5.6.3（已完成登录/分页 6 组梯度压测） |

## 五、目录结构

```
SoftwareTesting-Portfolio/
├── README.md                          # 本文件（作品集导读）
├── 部署与运行指南.md                   # 被测系统部署说明
├── docs/                              # 测试文档
│   ├── 00-被测系统功能清单.md
│   ├── 01-测试计划.md
│   ├── 04-性能测试方案.md
│   ├── 实验室管理系统-测试点设计（已标注）.xmind
│   ├── 测试用例-功能-129条-20251123.xlsx               # 129 条全量（9 模块，含实际结果列）
│   ├── 接口测试-Postman集合.json / 环境.json / 使用说明.md
│   ├── 接口测试用例表-10要素.xlsx                      # 27 条（14 主干 + 13 边界/参数）
│   ├── archive/                                        # 过程稿（早期版本，含已废弃用例表）
│   ├── 缺陷清单.xlsx                                     # 19 条缺陷
│   ├── 缺陷Issue正文.md                                  # 19 条缺陷的 Gitee Issue 录入正文
│   ├── Issue编号对照.md                                  # 缺陷编号与 Gitee Issue 对应关系
│   ├── 缺陷修复记录-BUG-010.md                           # 单条缺陷的修复与回归记录
│   ├── 性能测试报告.md                                   # 性能压测结果与瓶颈分析
│   └── 测试报告-实验室管理系统.md                        # 汇总报告
├── automation/                        # 接口自动化（31 条）
│   ├── config.py  api_client.py  conftest.py  pytest.ini
│   ├── test_auth.py  test_user_crud.py  test_equip_borrow.py    # 24 条单接口
│   ├── test_login_param.py + data/login_cases.json              # 6 条参数化
│   └── test_business_flow.py                                    # 1 条业务场景链
├── performance/                       # 性能测试
│   ├── login.jmx  bookpage.jmx        # JMeter 压测计划（参数化 threads/loops/ramp）
│   ├── bench.py                       # 轻量压测脚本（连接池 A/B 对照，支持 --keepalive）
│   ├── results/*.jtl                  # 6 组 JMeter 原始采样
│   ├── results/pool*_ab*.json         # 连接池 10/50 对照数据（各 3 轮 / 2 轮）
│   └── reports/*/index.html           # 6 份 JMeter HTML 报告
└── web_ui/                            # UI 自动化（33 条）
    ├── base/base_page.py
    ├── pages/                         # 9 个页面对象类
    ├── testcases/                     # 8 个用例文件
    ├── data/                          # 测试数据 json
    ├── drivers/                       # Chrome 157 驱动
    ├── config.py  tools.py  conftest.py  pytest.ini
    ├── report.html                    # 测试报告（可直接打开）
    └── README.md                      # UI 框架详细说明
```

## 六、如何运行

### 1. 启动被测系统

```bash
# 1) 数据库（MySQL 8.0，库名 lab）
mysql -uroot -p -e "CREATE DATABASE IF NOT EXISTS lab DEFAULT CHARSET utf8mb4;"
mysql -uroot -p lab < ../Laboratory-management-system-master/sql/lab.sql

# 2) 后端（JDK 8，端口 9090）：IDEA 运行 SpringbootApplication
# 3) 前端（端口 8080）
cd ../Laboratory-management-system-master/jhlab && npm install && npm run serve
```

测试账号：`admin / admin`（sys_user 表，密码明文）。

### 2. 接口自动化

```bash
cd automation

# 首次运行：建虚拟环境并装依赖
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt

# 执行全部用例
.venv\Scripts\python.exe -m pytest -v
# 预期：31 passed（24 单接口 + 6 参数化 + 1 业务链）
```

### 3. UI 自动化

```bash
cd web_ui

# 首次运行：建虚拟环境并装依赖
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt

# 执行全部用例
.venv\Scripts\python.exe -m pytest -v
# 预期：28 passed, 5 xfailed

# 冒烟（只跑核心）
.venv\Scripts\python.exe -m pytest -m critical -v

# 无头模式（PowerShell）
$env:HEADLESS="1"; .venv\Scripts\python.exe -m pytest -q
```

> UI 自动化详细说明见 `web_ui/README.md`（含 PO 分层、跳过图形验证码方案、运行方式）。

## 七、关键设计

1. **验证码处理**：登录页是前端 4 位图形验证码（前端生成+比对），UI 自动化用"接口登录拿 token → 写入 localStorage → 进首页"绕过。这是企业标准做法：UI 自动化专注业务页面，登录态用接口预置。

2. **BUG-005 由自动化发现**：写"还设备端到端"用例时校验库存一致性，发现设备被借 6 次库存仍是 5；查源码确认 `BorrowServiceImpl.save` 只插 borrow 表、未更新 `book.score`——同一设备可无限超借。这是**自动化发现深层缺陷**的实例。

3. **xfail 固化缺陷**：把 5 个已知 bug 写成"正确预期"的用例并标 `xfail(strict=True)`。缺陷存在则 xfailed（持续复现），修复后变 XPASS 报错提醒回归。

4. **分层设计**：接口层用 requests 快速验证业务；UI 层用 PO 模式覆盖页面交互；两层互补，接口跑 1.8 秒做回归，UI 跑 64 秒做端到端。

5. **数据一致性验证**：借阅/归还不仅看页面提示，还通过设备列表可用数量、数据库记录交叉校验。

## 八、简历描述（可直接用，均已真实做到）

> **实验室管理系统 | 软件测试实践项目**
> - 独立完成 SpringBoot + Vue 系统的测试全流程：XMind 测试点设计 → 129 条功能用例（8 要素）→ 功能执行 → 缺陷管理 → 接口/UI 自动化 → 测试报告
> - 接口自动化：pytest + requests + Allure，31 条用例全部通过，含 6 条参数化（json 数据驱动）与 1 条借还业务场景链，覆盖登录鉴权（JWT token）、设备 CRUD、借还与异常场景
> - UI 自动化：Selenium + PO 模式 + Allure，覆盖 9 个页面 33 条用例，含数据驱动、借阅/归还业务端到端、失败自动截图与日志
> - 发现并记录 18 个缺陷（严重 7 / 一般 6 / 轻微 5），其中 6 个严重：可用数量大于总量仍可入库、借阅/归还全链路用错字段导致库存永不扣减、邮箱登录通道完全不可用、前端数量校验被 parseInt 废掉致小数入库、save 接口零服务端校验可绕过前端写入非法数据、图片上传地址硬编码到作者公网服务器导致全局图片不可用；均通过阅读后端源码定位根因
> - 用 xfail 固化已知缺陷，实现缺陷的自动化持续复现与修复回归提醒
> - 性能测试：对登录、设备分页接口做 10/50/100 三档梯度并发压测，6 组共 1.17 万请求，0 错误
> - 性能调优验证：发现 JMeter 同机压测自身成为瓶颈（同配置三次结果差 40 倍），改用轻量客户端做连接池 10→50 的 A/B 对照，各 2~3 轮重复：50 并发延迟 -27%、吞吐 +36%，100 并发延迟 -29%、吞吐 +29%，据此把原「21 倍劣化=连接池不足」修正为「3.6 倍，连接池加剧排队但非断崖根因」

## 九、诚信声明

本作品集中**所有用例、缺陷、执行结果均为本人真实操作所得**：
- 功能用例的"实际结果"列由人工执行后填写；未执行的用例保持空白
- 接口/UI 自动化的通过数、耗时来自真实运行
- 18 个缺陷均由真实环境复现（含接口层直接构造请求），根因通过阅读源码确认
- 性能测试数据来自 JMeter 实际压测（6 组，原始结果在 `performance/results/`）；因压测端与服务端同机，**只写趋势不写绝对 QPS**
- 连接池调优对照由 `performance/bench.py` 实测，数据在 `performance/results/pool*_ab*.json`；其中 1 轮因外部干扰出现异常值（50 并发 971.9ms），已保留未删除，并在报告 5.6 节说明

以上数据均可在 `performance/results/`、`docs/` 中逐项复核。

## 十、后续可扩展

- 独立压测机复测：本机存在间歇性外部干扰，长连接超过约 25 并发出现未定位的断崖（见性能报告 5.6）
- 缺陷生命周期落地：19 条缺陷正文已备好（`docs/缺陷Issue正文.md`），19 条已全部建成 Gitee Issue，走 Open → 待修复 → 待回归 → Closed
- 视觉回归：截图像素对比
- CI 集成：GitHub Actions（需先解决云端环境依赖，成本较高，暂不实施）
