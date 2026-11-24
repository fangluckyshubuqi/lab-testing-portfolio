# Web UI 自动化测试框架（Selenium + pytest + Allure + PO 模式）

> 实验室管理系统 Web 端 UI 自动化，标准 PO 分层。
> **实测：28 条通过 + 5 条缺陷自动复现（xfailed），全量约 64 秒。**

## 一、能干什么

| 能力 | 说明 |
|------|------|
| 回归测试 | 前端改完跑一遍，40 秒确认 9 个页面没被改坏 |
| PO 分层 | 页面元素与用例解耦，页面改了只改 pages 层 |
| 数据驱动 | 测试数据放 json，一组代码跑多组数据 |
| 端到端流程 | 完整业务链（借阅添加 → 借阅列表查到记录） |
| **缺陷固化** | 把已知 bug 写成 xfail 用例，自动化持续复现缺陷 |
| 失败截图 | 用例失败自动截图存 img/ |
| 日志 | 每步操作写 log/web.log，按天切分 |
| 报告 | Allure 可视化报告 + pytest-html 单文件报告 |
| 无头运行 | 环境变量切换，适合 CI |
| 冒烟执行 | `-m critical` 只跑核心用例 |

## 二、目录结构（与课堂版 pythonProject8 对应）

| 课堂版 | 本项目 |
|--------|--------|
| `base/base.py` | `base/base_page.py` |
| `page/page_xxx.py` | `pages/xxx_page.py` |
| `script/test_xx.py` | `testcases/test_xx.py` |
| `tools.py` | `tools.py`（GetLog / read_json） |
| `config.py` / `conftest.py` / `pytest.ini` / `cmd_allure.py` | 同名或 `run_allure.py` |

```
web_ui/
├── base/base_page.py              基类：定位/输入/点击/显式等待/可见性/截图 + 日志
├── pages/                         9 个页面对象类
├── testcases/                     7 个文件
│   ├── test_01_login_ui.py        3 条
│   ├── test_02_equip_ui.py        4 条
│   ├── test_03_category_ui.py     4 条
│   ├── test_04_equip_add_ui.py    6 条（含 3 条数据驱动）
│   ├── test_05_borrow_ui.py       7 条（含 1 条端到端）
│   ├── test_06_goods_ui.py        3 条
│   ├── test_07_known_defects.py   4 条（已知缺陷固化，xfail）
│   └── test_08_return_flow.py     2 条（还设备端到端 + 库存一致性）
├── data/
│   ├── login_data.json
│   ├── equip_data.json            数据驱动数据
│   └── test_upload.txt            非图片文件（用于验证 BUG-003）
├── drivers/chromedriver-win64/    Chrome 157 匹配驱动
├── img/                           失败截图
├── log/web.log                    运行日志
├── config.py  tools.py  conftest.py  pytest.ini  run_allure.py  requirements.txt
├── report.html                    pytest-html 报告
└── allure-report/index.html       Allure 报告
```

## 三、运行方式

**前置**：后端 9090 + 前端 8080 必须启动；Python 用 `SoftwareTesting-Portfolio\.venv`。

```bash
cd D:\laboratory_cos\Laboratory-management-system-master\SoftwareTesting-Portfolio\web_ui

# 全量（有头，能看到浏览器操作）
..\.venv\Scripts\python.exe -m pytest -v

# 冒烟（只跑核心 2 条）
..\.venv\Scripts\python.exe -m pytest -m critical -v

# 单模块
..\.venv\Scripts\python.exe -m pytest testcases/test_05_borrow_ui.py -v

# 看已知缺陷是否还存在（4 条 xfail）
..\.venv\Scripts\python.exe -m pytest testcases/test_07_known_defects.py -v

# 出报告
..\.venv\Scripts\python.exe -m pytest --alluredir=./allure-results --clean-alluredir --html=./report.html --self-contained-html
"C:/Users/35733/.workbuddy/binaries/node/versions/22.22.2/allure.cmd" generate ./allure-results -o ./allure-report --clean
```

无头模式（PowerShell）：`$env:HEADLESS="1"; ..\.venv\Scripts\python.exe -m pytest -q`

PyCharm：解释器选 `SoftwareTesting-Portfolio\.venv\Scripts\python.exe`，Working directory 设 `web_ui`。

## 四、用例覆盖（28 通过 + 5 已知缺陷）

| 模块 | 通过 | 说明 |
|------|------|------|
| 登录页 | 3 | 元素齐全、输入回显、注册跳转 |
| 设备列表 | 4 | 登录态、表格加载、搜索、重置 |
| 设备分类 | 4 | 添加字段、提交成功、列表、搜索 |
| 设备添加 | 6 | 字段、必填校验、提交成功 + 数据驱动 3 组 |
| 借阅/还设备 | 9 | 字段、未选设备校验、列表、搜索、端到端、还设备表头 |
| 设备报修 | 3 | 元素、搜索、创建弹窗 |
| **还设备闭环** | **1** | 借阅 → 还设备 → 还设备列表查到记录（端到端） |
| **已知缺陷** | **5 xfail** | BUG-001/002/003/004/005 自动复现 |

## 五、缺陷管理怎么做（重点）

### 1. 自动化和提 bug 的关系

**自动化不会自己"提 bug"**，它的作用是：
- 断言失败 = 实际结果 ≠ 预期结果 = **缺陷线索**
- 失败时自动截图 + 记录日志 = **缺陷证据**
- 把已知 bug 写成 xfail 用例 = **持续复现缺陷**，防止修复后又复发

**提单、定级、跟踪、验收仍然是人的工作**（工具是禅道/Jira/Excel）。

### 2. 用 xfail 固化已知缺陷（本项目的做法）

`test_07_known_defects.py`（4 条）+ `test_08_return_flow.py`（1 条）把 5 个 bug 的"正确预期"写成断言：

```python
@pytest.mark.xfail(reason="已知缺陷 BUG-001：数量为0可添加成功", strict=True)
def test_bug001_zero_quantity_should_be_rejected(self, logged_in_driver):
    ...
    assert not page.has_notify(), "【BUG-001】数量为0竟然提交成功"
```

> **实测发现**：BUG-005（借阅不扣库存）就是写端到端用例时**新发现的**——TS30-001 被借 6 次，
> 库存始终是 5。后端 `BorrowServiceImpl.save` 只 insert borrow 表，未 update `book.score`。

效果：
- 缺陷存在 → 断言失败 → 标记为 **xfailed**（预期失败，不算坏）
- 缺陷被修复 → 用例通过 → 变成 **XPASS(strict)** 报错 → 提醒你"该去掉 xfail 标记了"

**这就是自动化"发现并跟踪" bug 的正确姿势**，面试很好讲。

### 3. 缺陷生命周期（人的流程）

```
发现 → 复现（稳定重现） → 记录（标题/步骤/数据/预期/实际/环境/截图/严重程度）
     → 提单（禅道：测试→Bug→提Bug） → 指派开发
     → 开发修复（已解决） → 测试回归验证 → 关闭 / 重开
```

严重程度参考：致命（系统崩溃/数据丢失）、严重（主流程不可用/数据错误）、一般（功能异常有替代）、轻微（文案/样式）。

## 六、关键设计（面试可讲）

1. **跳过登录页**：登录页是前端 4 位图形验证码，用接口登录拿 token 写 localStorage 绕过。UI 自动化专注业务页面，登录态用接口预置。
2. **PO 模式**：BasePage 放公共操作，每页一个 Page 类，用例只调方法。
3. **is_exist ≠ is_visible**：`el-dialog` 关闭时元素仍在 DOM（display:none），必须用可见性判断。
4. **el-select 取值**：选中值读 `.el-select input` 的 value；下拉项要过滤 `is_displayed()` 防点到隐藏项。
5. **xfail 固化管理缺陷**：见上节。
6. **数据驱动**：`read_json` + `parametrize`。

## 七、还能继续做

pytest-xdist 并发执行、接入 GitHub Actions 定时跑、视觉回归对比。

## 八、注意事项

- 运行前确认 9090 / 8080 已启动
- 驱动需与 Chrome 大版本一致（Chrome 157 / 驱动 157.0.8103.78）
- 数据驱动与缺陷用例会真实写入数据（标准码带时间戳，不冲突）
