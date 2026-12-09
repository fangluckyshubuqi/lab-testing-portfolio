# 缺陷 Issue 正文（用于 Gitee 缺陷跟踪）

> 用途：把 `缺陷清单.xlsx` 中的 19 条缺陷录入 Gitee Issue，形成可追溯的缺陷生命周期。
> 使用方法：在仓库 → Issues → 新建 Issue，标题与正文分别复制下方内容，标签按「建议标签」勾选。
>
> 统一环境（每条 Issue 正文中已包含，无需重复说明）：
> Windows 11 / JDK 8 / MySQL 8.0（库名 lab）/ 后端 http://localhost:9090 / 前端 http://localhost:8080 / Chrome 最新版

## 建议标签体系

| 标签 | 含义 |
|------|------|
| `P0` | 阻塞主流程，必须当版修复 |
| `P1` | 严重，影响核心功能或数据正确性 |
| `P2` | 一般/轻微，影响体验 |
| `功能缺陷` `易用性缺陷` `配置缺陷` | 缺陷类型 |
| `待修复` `待回归` `已关闭` | 生命周期状态（用标签或 Issue 状态流转） |

## 状态流转约定

```
新建(Open) ──开发确认──> 待修复 ──提交修复──> 待回归 ──回归通过──> 已关闭(Closed)
                                              └─回归失败──> 重新打开
```

关闭时必须在评论里写明回归结论（版本、复测步骤、实际结果），保证问题可追溯。

---

## BUG-001

**Issue**：[IKYV3E](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3E)

**标题**：`[P2][设备管理] 数量为 0 的设备可以添加成功，缺少下限校验`

**建议标签**：`P2` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. 管理员 admin 已登录
2. 已进入「设备管理 → 设备添加」页面

### 复现步骤
1. 名称填「测试设备A」，标准码填「BUG-A001」，可用数量填 1
2. 数量填 `0`
3. 点击【提交】
4. 回到设备列表查看结果

### 测试数据
名称=测试设备A；标准码=BUG-A001；数量=0；可用数量=1

### 预期结果
数量必须大于 0。输入 0 时应提交失败，并提示「数量必须大于 0」

### 实际结果
提交成功，设备列表中出现该记录，数量为 0 的设备被正常创建

### 影响
设备台账出现数量为 0 的无效数据，后续借阅、统计报表的基数被污染

### 根因分析
- 后端 `EquipController.save` 未对数量做任何校验
- 前端 `checkNums` 规则为 `value < 0` 才拦截，`0` 被放行

### 修复建议
前后端同时补 `数量 > 0` 校验：前端把规则改为 `value <= 0`，后端在 save 前加 `if (nums == null || nums <= 0)` 抛业务异常

### 附件
建议提交时附：设备列表中出现「数量=0」记录的截图
```

---

## BUG-002

**Issue**：[IKYRZ9](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZ9)

**标题**：`[P1][设备管理] 可用数量大于总数量时仍可添加成功，数据逻辑矛盾`

**建议标签**：`P1` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. 管理员 admin 已登录
2. 已进入「设备管理 → 设备添加」页面

### 复现步骤
1. 填写名称、标准码
2. 数量填 `0`
3. 可用数量填 `1`（大于总数）
4. 点击【提交】
5. 到设备列表查看该记录

### 测试数据
名称=测试设备B；标准码=BUG-B002；数量=0；可用数量=1

### 预期结果
可用数量不应大于总数量。系统应校验 `可用数量 <= 数量`，不满足则提交失败并给出提示

### 实际结果
提交成功，列表出现「数量=0、可用数量=1」的设备，数据自相矛盾

### 影响
库存在业务上不可解释：0 台设备却有 1 台可借，借还逻辑和库存校验全部失去意义

### 根因分析
- 前端可用数量输入范围为 1~50，数量字段无下限约束，两个字段之间没有联动校验
- 后端未做 `available <= total` 的一致性校验

### 修复建议
1. 前端：数量变化时联动修正可用数量上限，并校验 `可用数量 <= 数量`
2. 后端：保存前强制校验，作为最后防线（前端校验可绕过）
```

---

## BUG-003

**Issue**：[IKYRZA](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZA)

**标题**：`[P1][设备管理] 上传 .txt 等非图片文件仍可添加成功，缺少格式白名单`

**建议标签**：`P1` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. 管理员 admin 已登录
2. 本地准备一个 `test.txt` 文件

### 复现步骤
1. 进入「设备添加」页面，填写所有必填项
2. 点击设备图片的【点击上传】，选择 `test.txt`
3. 点击【提交】
4. 查看该设备的图片字段

### 测试数据
文件=test.txt（非图片）；名称=测试设备C；标准码=BUG-C003；数量=2

### 预期结果
非图片格式应上传失败，并提示「仅支持 jpg/png 等图片格式」

### 实际结果
上传成功，设备添加成功，图片字段记录了一个非图片文件

### 影响
1. 可上传任意类型文件（含脚本、可执行文件），存在安全风险
2. 前端展示图片时裂图，页面体验受损

### 根因分析
后端 `FileController.upload` 只取 `FileUtil.extName(originalFilename)` 直接存储，未做 MIME / 扩展名白名单校验。

补充复测（本轮的加重证据）：
1. 把 `test.txt` 改名为 `test.png` 后再上传，同样成功 —— 证明服务端**既没有校验扩展名与文件头是否匹配，也没有校验 MIME**，属于"完全没有类型校验"，而不是"只认后缀"
2. 该接口不带 token 直接 `POST /file/upload` 同样返回 200 并落盘（未登录可写），匿名用户即可向服务器磁盘写入任意文件

### 修复建议
1. 后端按后缀白名单校验（jpg/jpeg/png/gif），并校验 `Content-Type`
2. 上传目录与 Web 访问目录分离，禁止直接执行上传目录内的文件
3. 文件名使用 UUID 重命名，避免路径穿越
```

---

## BUG-004

**Issue**：[IKZJJA](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJA)

**标题**：`[P3][设备管理] 数量输入非数字时无任何错误提示，用户无法感知失败原因`

**建议标签**：`P3` `易用性缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. 管理员 admin 已登录
2. 已进入「设备添加」页面

### 复现步骤
1. 填写名称、标准码
2. 数量输入 `abc`
3. 观察页面反馈
4. 点击【提交】

### 测试数据
名称=测试设备D；标准码=BUG-D004；数量=abc

### 预期结果
数量框下方或输入时明确提示「请输入数字」，告知用户无法提交的原因

### 实际结果
页面无任何错误提示；点击【提交】也没有反应，用户不知道哪里出了问题

### 影响
用户卡在提交环节且无反馈，只能反复尝试，属于典型的「静默失败」

### 根因分析
前端 `checkNums` 用 `parseInt('abc')` 得到 `NaN`，而 `NaN < 0` 为 `false`，校验被误判为通过；
提交后被后端类型转换拦截，但前端未处理该异常，因此页面无提示

### 修复建议
前端改用 `Number.isNaN()` 或正则判断整数，并在校验失败时给出可见的错误文案
```

---

## BUG-005

**Issue**：[IKYRZB](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZB)

**标题**：`[P1][借阅管理] 借阅成功后设备可用数量未扣减，同一设备可无限超借`

**建议标签**：`P1` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. 设备 `TS30-001` 的可用数量为 5
2. 管理员 admin 已登录

### 复现步骤
1. 设备列表搜索 `TS30-001`，记录当前可用数量
2. 进入「借阅管理 → 借阅添加」，选择 `TS30-001`，借出 1 台并提交
3. 返回设备列表，再次查看 `TS30-001` 的可用数量
4. 重复借阅 6 次，观察可用数量变化

### 测试数据
设备=TS30-001；借阅数量=1 台；用户名称=张三；联系方式=13800000001；借出天数=7

### 预期结果
借阅成功后可用数量由 5 减为 4；归还后恢复为 5；可用数量为 0 时应禁止继续借出

### 实际结果
可用数量始终为 5，连续借阅 6 次后仍为 5。库存从未扣减，同一台设备可被无限次借出

### 影响
**严重**：库存数据完全失真，实物只有 5 台却能开出无限张借阅单，直接影响资产管理和归还核对

### 根因分析
- 借阅侧：`BorrowServiceImpl.save` 只向 borrow 表 insert 记录，未执行 `update book set score = score - ?`
- 归还侧：`saveRetur` 也只向 retur 表插记录，没有把库存加回来
- 借阅前也没有「可用数量是否充足」的前置校验

### 复现方式
该缺陷由 UI 自动化 `test_08_return_flow.py`（借阅→归还端到端，交叉校验设备可用数量）自动发现，可稳定复现

### 修复建议
1. `save` 中开启事务，扣减库存并校验 `score >= 借出数量`，影响行数为 0 时回滚并提示「库存不足」
2. `saveRetur` 中对应回补库存
3. 增加数据库唯一/检查约束或乐观锁，防止并发超借
```

---

## BUG-006

**Issue**：[IKYRZC](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZC)

**标题**：`[P1][登录鉴权] 邮箱验证码登录完全不可用：发码接口被拦截 401，邮件服务认证失败 550`

**建议标签**：`P1` `功能缺陷` `配置缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. admin 账号已注册，绑定邮箱 `3102528743@qq.com`
2. 后端已启动

### 复现步骤
1. 打开登录页，切换到「邮箱登录」Tab
2. 输入 `3102528743@qq.com`
3. 点击【点击发送】，观察页面反馈（无任何提示）
4. 用接口工具直接请求 `GET /user/email/3102528743@qq.com/1`（不带 token）
5. 带上有效 token 再请求一次

### 测试数据
邮箱=3102528743@qq.com；接口=GET /user/email/{email}/{type}；type=1

### 预期结果
发送成功，邮箱收到 4 位数字验证码，前端提示「发送成功」并开始 60 秒倒计时

### 实际结果
1. 不带 token：返回 `401 无token，请重新登录`，前端无任何提示（用户看到的现象是「点了发送没反应」）
2. 带 token：返回 `500 Internal Server Error`
3. 直接用邮件客户端登录 `smtp.163.com` 验证，报 `550 User has no permission`（授权码已失效）
4. 同类白名单接口 `/user/message`、`/user/equip` 也均返回 401

### 影响
**严重**：邮箱验证码登录通道完全不可用；连带「找回密码」同样依赖发信接口，一并不可用，用户一旦忘记密码无法自助恢复

### 根因分析
1. **鉴权配置失效**：`InterceptorConfig` 中虽写了 `excludePathPatterns("/user/**", "/user/email/**")`，但实际未生效——`/echarts/members` 可正常放行，而所有 `/user/*` 仍被 JWT 拦截器拦下
2. **邮件配置过期**：`application.yml` 中的 163 邮箱授权码是 2022 年申请的，已失效，导致发信时鉴权失败
3. 前端未对发送失败的响应做任何提示，把接口错误吞掉了，故障表现为「无反应」

### 修复建议
1. 排查拦截器注册顺序与 `addPathPatterns` 的重叠，确认白名单真正生效（建议加单测覆盖）
2. 重新申请 163 授权码，或将邮件配置外置到环境变量，避免密钥入库
3. 前端统一处理发送失败场景，提示「发送失败，请稍后重试」
```

---

## BUG-007

**Issue**：[IKYRZD](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZD)

**标题**：`[P1][设备管理] 数量校验被 parseInt 吞掉，1.5 可入库、非数字提交后界面无任何提示`

**建议标签**：`P1` `功能缺陷` `易用性缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. 管理员 admin 已登录
2. 已进入「设备管理 → 设备添加」页面

### 复现步骤
场景一：小数
1. 名称填「测试小数」，标准码填「FLOAT-001」，可用数量填 1
2. 数量填 `1.5`
3. 点击【提交】→ 提示「新增成功」
4. 回设备列表查看数量

场景二：非数字
1. 数量填 `abc`
2. 点击【提交】
3. 观察页面反馈

### 测试数据
场景一：数量=1.5；场景二：数量=abc

### 预期结果
数量必须为整数。`1.5` 应提示「请输入整数」并阻止提交；`abc` 应给出明确错误提示

### 实际结果
- 场景一：提交成功，入库后数量被截断为 `1`，数据静默失真
- 场景二：提交后界面无任何提示，按钮点了像没反应；按 F12 可见请求返回 400，响应被 console.log 吞掉

### 影响
1. 用户以为填了 1.5，实际入库 1，台账数据与实际不符
2. 校验失败时用户得不到任何反馈，会反复点击提交，产生重复操作

### 根因分析
1. `EquipAdd.vue:76-82` 的 `checkNums` 先把入参 parseInt 再比较：
   - `parseInt('1.5')` → `1`，`1 < 0` 与 `1 >= 1000` 均为 false，校验通过
   - `parseInt('abc')` → `NaN`，`NaN < 0` 与 `NaN >= 1000` 均为 false，校验同样通过（NaN 参与比较恒为 false）
2. 同一函数在 `callback(new Error(...))` 之后又无条件执行了一次 `callback()`，属于二次回调，逻辑不严谨
3. `request.js:48-51` 对非 2xx 响应仅执行 `console.log('err' + error)` 并 reject
4. `EquipAdd.vue:113-127` 的 `save()` 只有 `.then()`，没有 `.catch()`，reject 后界面无提示

### 修复建议
1. 前端改用 `Number.isInteger(Number(value))` 判断，拒绝小数与非数字；`callback` 分支加 `return`，避免二次回调
2. `request.js` 的 error 分支统一弹出 `this.$message.error('请求失败：' + ...)`
3. `save()` 补 `.catch()`，保证任何失败路径都有用户可见反馈
4. 与服务端校验（BUG-008）同批修复，前端仅作体验优化，不作为唯一防线

### 附件
设备列表中「数量=1」的记录截图 + F12 Network 中 400 响应截图
```

---

## BUG-008

**Issue**：[IKYV3A](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3A)

**标题**：`[P1][设备管理] /book/save 接口无任何服务端校验，绕过前端即可写入非法数据`

**建议标签**：`P1` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / MySQL 8.0（库名 lab）

### 前置条件
1. 已获取管理员 token（POST /user/login，admin/admin）
2. 使用 Postman 或 curl 直接调用接口

### 复现步骤
1. POST /book/save，Body 中 nums 传 `0`
2. POST /book/save，Body 中 nums 传 `1.5`
3. POST /book/save，Body 中 nums 传 `"abc"`
4. 分别查询 book 表核对结果

### 测试数据
{"name":"绕过校验A","bookNo":"BYPASS-001","nums":0,"score":1}
{"name":"绕过校验B","bookNo":"BYPASS-002","nums":1.5,"score":1}
{"name":"绕过校验C","bookNo":"BYPASS-003","nums":"abc","score":1}

### 预期结果
服务端应校验数量为正整数、可用数量不大于总数，非法数据一律拒绝并返回明确错误码

### 实际结果
- nums=0：入库成功
- nums=1.5：入库成功，被 MySQL 截断为 1
- nums=abc：返回 400，但错误信息为数据库类型转换异常，非业务提示

### 影响
前端的所有数量限制（0、负数、1000 上限、可用数≤总数）都只是「界面约束」，任何绕过前端的调用（Postman、脚本、恶意请求）都能写入非法数据，台账数据不可信

### 根因分析
- `BookController.save` 方法体只有一行 `bookService.save(obj)`，无 `@Valid`、无参数校验
- `Book` 实体字段无 `@NotNull` / `@Min` / `@Max` 等校验注解
- `BookService.save` 的 `try-catch` 把数据库异常统一转成「数据插入错误」，掩盖了真实原因

### 修复建议
1. 在 `Book` 实体或专用 DTO 上加 `@NotNull`、`@Min(1)`、`@Max(999)`、`@Digits(integer=3,fraction=0)`
2. Controller 参数改为 `@Valid @RequestBody Book obj`，并开启 `@Validated`
3. Service 层补业务校验：`score <= nums`
4. 统一异常处理补 `MethodArgumentNotValidException` 分支，返回字段级错误信息

### 附件
Postman 三次请求的响应截图 + book 表查询结果截图
```

---

## BUG-009

**Issue**：[IKYV3F](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3F)

**标题**：`[P2][设备分类] 分类名称可重复、超长触发 HTTP 500，且界面无任何提示`

**建议标签**：`P2` `功能缺陷` `易用性缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / MySQL 8.0（库名 lab）

### 前置条件
1. 管理员 admin 已登录
2. 已进入「设备分类 → 新增分类」页面
3. 库中已存在一级分类「全站仪」（id=1，2022-10-26）

### 复现步骤
场景一：重名
1. 名称填「全站仪」，备注填「无」→ 点击【提交】→ 提示新增成功
2. 回分类列表查看

场景二：超长
1. 名称填 501 个字符（或备注填 501 个字符）
2. 点击【提交】
3. 观察页面反馈

### 测试数据
场景一：name=全站仪，remark=无
场景二：name=`A`×501 / remark=`B`×501

### 预期结果
1. 分类名称应唯一，重复时提示「分类名称已存在」
2. 名称与备注长度应与字段上限一致（varchar(255)），超长时提示「最多 255 个字符」，不落库

### 实际结果
- 场景一：提交成功，列表同时出现两条「全站仪」（id=1 与 id=16），分类选择器里出现两个同名选项
- 场景二：接口返回 HTTP 500 Internal Server Error，响应体为 Spring 默认错误结构（含 timestamp/status/error/path），非项目统一 Result 格式；界面上点击提交后**无任何提示**，表单内容也不清空
- 边界实测：名称 255 字符提交成功，256 字符即返回 500，与 `varchar(255)` 完全吻合

### 影响
1. 同名分类并存，设备归属无法区分，分类树与统计报表口径混乱
2. 超长输入直接暴露服务器内部错误，且前端静默，用户无从判断是网络问题还是数据问题，只能反复重试

### 根因分析
1. `category` 表 `name` 字段无唯一索引（仅有主键），`CategoryController.save` 亦无重名校验
2. `CategoryController.save` 只有一行 `categoryService.save(obj)`，无 `@Valid`、无长度校验
3. `category.name` / `remark` 均为 `varchar(255)`，MySQL 8.0 默认严格模式下超长抛 `Data too long for column`，`CategoryService` 未捕获，异常直接冒泡到 Spring 默认错误处理
4. `GlobalExceptionHandler` 只注册了 `ServiceException` 处理器，通用 `Exception` 处理器整段被注释（文件第 30-42 行），因此这类异常无兜底
5. `CategoryAdd.vue:38-45` 的 `save()` 无 `.catch()`，`request.js` 对非 2xx 仅 console.log，导致界面静默

### 修复建议
1. `category.name` 建唯一索引（或按 pid + name 建联合唯一索引），Service 层先查重再提示
2. 前端 `rules` 补 `max: 255`；后端用 `@Size(max=255)` 兜底
3. 打开 `GlobalExceptionHandler` 中注释掉的 `Exception` 分支，统一返回 Result 格式，避免 500 裸奔
4. 前端提交失败必须给提示，不能静默

### 附件
分类列表出现两条「全站仪」的截图 + 501 字符提交时 F12 Network 中 500 响应截图
```

---

## BUG-010

**Issue**：[IKZJJB](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJB)

**标题**：`[P3][设备管理] 标准码重复时提示「数据插入错误」，无法指导用户修正`

**建议标签**：`P3` `易用性缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080

### 前置条件
1. 管理员 admin 已登录
2. 库中已存在标准码 `TS30-001`

### 复现步骤
1. 进入「设备管理 → 设备添加」
2. 名称填「重复标准版码」，标准码填 `TS30-001`，数量填 2，可用数量填 2
3. 点击【提交】
4. 观察右上角提示

### 测试数据
名称=重复标准版码；标准码=TS30-001；数量=2；可用数量=2

### 预期结果
提示「标准码 TS30-001 已存在，请更换」，并定位到标准码输入框

### 实际结果
数据被正确拦截未写入（book 表未新增记录），但右上角仅提示「数据插入错误」，用户无法判断是标准码冲突、字段超长还是数据库故障

### 影响
数据安全性没问题，但错误信息无指向性，用户会反复换名字重试，最终放弃或误判为系统故障

### 根因分析
`BookService.save` 的异常处理把范围放大到了 `catch (Exception e)`，任何插入失败都统一抛出 `ServiceException("数据插入错误")`，把 `Duplicate entry 'TS30-001' for key 'book_no_index'` 这条关键信息丢弃了

### 修复建议
1. 插入前先按 book_no 查一次，命中则抛「标准码已存在」
2. 或在 catch 中区分 `DuplicateKeyException` 单独提示，其余异常才走「数据插入错误」
3. 前端提示带上字段名，便于用户直接定位

### 附件
提交后右上角「数据插入错误」toast 截图
```

---

## BUG-011

**Issue**：[IKYV3C](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3C)

**标题**：`[P1][设备管理] 图片上传地址硬编码为外部服务器，本机部署后上传必然失败，列表图片全部「加载失败」`

**建议标签**：`P1` `功能缺陷` `配置缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / Chrome

### 前置条件
1. 管理员 admin 已登录
2. 任意设备列表页（已有 3 台设备带图片字段）

### 复现步骤
1. 打开「设备管理 → 设备列表」→ 观察「设备图片」列 → 全部显示「加载失败」
2. 进入「设备添加」，填写必填项后点【点击上传】，选一张本地图片
3. 缩略图区域显示为破图 + 文件名
4. 点【提交】→ 提示「新增成功」
5. 查库：`select cover from book order by id desc limit 1` → 结果为空字符串

### 测试数据
上传文件=Mysql安装.png；名称=维尔；标准码=23456；数量=1

### 预期结果
上传成功后返回本机可访问的 URL，写入 `book.cover`，列表「设备图片」列显示缩略图，点击可预览

### 实际结果
1. 上传后 `sys_file` 表无新增记录、`lab-files` 目录无新增文件 —— 请求根本没有到达本机后端
2. `book.cover` 为空，设备仍以「新增成功」入库
3. 列表图片列全部「加载失败」；新上传的设备也没有图

### 影响
1. 本机部署后图片上传功能**整体不可用**，且失败没有任何提示，用户会以为是自己没选对文件
2. 所有设备、物品、公告的图片均无法展示，系统看起来「坏了一半」
3. 若原作者的服务器仍在运行，生产数据会被写到**第三方服务器**上，属于数据外流风险

### 根因分析
1. 上传地址被写死成原作者的公网服务器 `http://47.103.201.137:9090/...`，**共 10 个页面中招**：`EquipAdd.vue:54`、`EquipEdit.vue:54`、`Goods.vue:82`、`Equip.vue:24`、`Article.vue`、`Item.vue`、`Message.vue`、`Notice.vue`、`Package.vue`、`Reserve.vue`。本机部署后该地址不可达，`on-success` 不触发，`form.cover` 始终为空；而设备保存接口不校验 cover 是否为空，于是出现「图没传上、设备照样新增成功」
2. 对照组：`File.vue:9` 用的是 `'http://' + serverIp + ':9090/file/upload'`，说明项目里本来就有正确的配置方式，其余页面没跟上
3. `EquipAdd.vue:43-51` 还留着一整段被注释掉的旧写法（`http://localhost:9090/book/file/upload`），说明该配置被反复改动过
4. 附件下载接口 `FileController.download` 强制设置 `Content-Disposition: attachment` 与 `Content-Type: application/octet-stream`，即使文件存在也不适合作为图片直链
5. 文件不存在时，`download` 直接 `FileUtil.readBytes(uploadFile)` 抛 `FileNotFoundException`，无兜底 → 返回 **500** 而不是 404
6. 历史文件被清理后（`lab-files` 目录为空），3 台带 cover 的设备访问图片一律 500，进一步放大了「全都加载失败」的现象

### 修复建议
1. 上传地址改为配置项（`public/config.js` 的 serverIp），禁止硬编码 IP；清理注释掉的死代码
2. 设备保存时校验 `cover`，为空则提示「请先上传设备图片」
3. `download` 改为按文件类型设置 `Content-Type`（png/jpg 直接 `image/png`），并去掉 `attachment`，改用 `inline`
4. 文件不存在时返回 404 并给出友好提示，不要抛 500
5. 补一个迁移脚本或占位图，处理已失效的历史 cover

### 附件
设备列表图片列「加载失败」截图 + 上传后破图缩略图 + `sys_file`/`lab-files` 均无新增的截图
```

---

## BUG-012

**Issue**：[IKYV3G](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3G)

**标题**：`[P2][设备管理] 出厂日期用字符串存储且无格式校验，`2022-13-45` 可原样入库`

**建议标签**：`P2` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / MySQL 8.0（库名 lab）

### 前置条件
1. 已获取管理员 token
2. 使用 Postman 或 curl 直接调用接口

### 复现步骤
1. POST /book/save，`publishDate` 传 `"2022-13-45"`
2. 返回 `{"code":"200"}`，提示成功
3. 查库 `select publish_date from book where book_no='DATE-001'`
4. 再传 `"not-a-date"`、`"2022/02/14"` 等非标准格式，观察是否同样入库

### 测试数据
{"name":"日期校验测试","bookNo":"DATE-001","nums":1,"score":1,"publishDate":"2022-13-45"}

### 预期结果
出厂日期必须是合法的 `yyyy-MM-dd` 日期，`2022-13-45`（13 月 45 日）应被拒绝并提示格式错误

### 实际结果
提交成功，库中 `publish_date` 字段原样保存为字符串 `2022-13-45`

### 影响
1. 台账中出现现实中不存在的日期，按日期排序、按月统计、导出报表全部失真
2. 页面上的日期控件会「自动纠正」非法输入，掩盖了后端不校验的事实，属于**界面看着正常、数据已经脏了**
3. 后续如果改成真实日期类型或做时间计算，这批脏数据会直接引发转换异常

### 根因分析
1. `Book.publishDate` 声明为 `String` 而非 `LocalDate`，Jackson 反序列化时不做任何日期解析
2. 数据库对应列为 `varchar`，MySQL 同样不校验
3. `BookController.save` 无 `@Valid`、无 `@Pattern`，`BookService.save` 也无业务校验
4. 前端 `el-date-picker` 的自动纠正只发生在控件层，绕过控件即失效

### 修复建议
1. 实体字段改为 `LocalDate`，配合 `@JsonFormat(pattern="yyyy-MM-dd")`，让非法日期在反序列化阶段即报错
2. 或保留 String 但加 `@Pattern(regexp="^\\d{4}-\\d{2}-\\d{2}$")` + 业务层 `LocalDate.parse` 校验
3. 数据库列改为 `date` 类型
4. 存量脏数据清理后再加约束，避免迁移失败

### 附件
Postman 提交 `2022-13-45` 返回 200 的截图 + `select publish_date` 结果截图
```

---

## BUG-013

**Issue**：[IKZJJ7](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJ7)

**标题**：`[P2][设备分类] 删除含子分类的父节点不校验、不级联，子分类变成无法管理的孤儿数据`

**建议标签**：`P2` `功能缺陷` `数据缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / MySQL 8.0（库名 lab）

### 前置条件
1. 管理员 admin 已登录
2. 分类树中存在父节点「全站仪」（id=1），其下有子分类「徕卡」（id=2，pid=1）

### 复现步骤
1. 进入「设备分类 → 分类列表」
2. 在「全站仪」这一行点【删除】→ 确认
3. 提示删除成功，列表中「全站仪」与「徕卡」同时消失（看起来像级联删除）
4. 执行 `select id,name,pid from category where id=2` 核对

### 测试数据
被删父节点：全站仪（id=1）；其子节点：徕卡（id=2，pid=1）

### 预期结果
两种都可接受：① 拒绝删除并提示「该分类下存在子分类，请先删除子分类」；② 级联删除父节点及其所有子节点

### 实际结果
父节点被物理删除，**子节点「徕卡」仍留在库中**，`pid=1` 指向一个已不存在的记录 —— 界面上因为树形渲染从根节点递归，挂不上的子节点直接不显示，所以「看起来」是被一起删掉了，实际是变成了孤儿数据

### 影响
1. 孤儿分类无法通过任何界面入口看到或删除，只能手工改库
2. 设备表 `category` 字段仍保存着「全站仪>徕卡」这样的路径字符串，但这些分类已不存在，设备分类显示为空
3. 数据越积越脏，后续做分类统计、下拉选择时会出现"选不中"的异常

### 根因分析
1. `CategoryService.deleteById` 方法体只有一行 `categoryMapper.deleteById(id)`，既没有查询子节点，也没有级联删除
2. `category` 表 `pid` 字段无外键约束，数据库层也不会拦截
3. 前端删除前只有一次 `el-popconfirm` 确认，未调用任何"是否含子节点"的检查接口
4. 前端树形渲染依赖 `pid` 递归挂载，孤儿节点因找不到父级而静默丢失，掩盖了数据问题

### 修复建议
1. 删除前先 `select count(*) from category where pid = #{id}`，大于 0 则抛业务异常提示先删子分类
2. 或改逻辑删除（`deleted` 标记），删除父节点时同步标记子孙节点
3. 数据库补 `pid` 外键或至少加应用层校验
4. 提供一条孤儿数据巡检 SQL，纳入日常数据质量检查

### 附件
删除前分类树截图 + 删除后列表截图 + `select * from category where pid=1` 仍有记录截图
```

---

## BUG-014

**Issue**：[IL00PB](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IL00PB)

**标题**：`[P3][借阅管理] 已归还的记录仍显示「已过期」「即将到期」红色标签`

**建议标签**：`P3` `易用性缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080

### 前置条件
1. 管理员 admin 已登录
2. 借阅表中存在已归还记录，如 id=3（2022-10-26 借出，2022-10-28 归还）

### 复现步骤
1. 进入「借阅管理 → 借阅列表」
2. 把这批已归还记录的 `return_date` 与当天日期对比（2022-10-28 早于今天）
3. 观察「过期提醒」列

### 测试数据
id=3：status=已归还，return_date=2022-10-28
id=31：status=已归还，return_date=2026-11-30

### 预期结果
已归还的记录不应再出现过期提醒，该列应为空或显示「已归还」

### 实际结果
- id=3、id=4（2022 年就已归还）今天仍显示红色「已过期」
- id=27、id=29、id=31、id=32（已归还，应还日期是明天）显示「即将到期」

### 影响
1. 列表被大量红色「已过期」占据，真正的逾期未还记录被淹没，提醒失去意义
2. 用户会误以为还有一堆设备没还，反复核对

### 根因分析
`BorrowService.page()` 中计算提醒状态的逻辑只比较 `returnDate` 与 `LocalDate.now()`，**完全没有判断 `status`**：

只有 returnDate 参与判断，`status="已归还"` 的记录同样会被打上「已过期」「即将到期」标签

### 修复建议
1. 计算前先判断状态：`if ("已归还".equals(borrow.getStatus())) { borrow.setNote(""); continue; }`
2. 或将「过期提醒」改为只对未归还记录生效的筛选条件，而不是无条件计算
3. 建议同时补一条规则：已归还但归还时间晚于应还日期的，标「逾期归还」，这才是正确的业务语义

### 附件
借阅列表第 3 页 id=3/4 显示「已过期」但状态为「已归还」的截图
```

---

## BUG-015

**Issue**：[IKZJJ8](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJ8)

**标题**：`[P2][设备管理] 删除设备不校验未归还借阅，借阅记录悬空、库存凭空消失`

**建议标签**：`P2` `功能缺陷` `数据缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / MySQL 8.0（库名 lab）

### 前置条件
1. 已获取管理员 token
2. 库中新建一台设备，标准码 `DEL-GUARD-001`，数量 2、可用 2

### 复现步骤
1. POST /borrow/save 借出该设备（days=1）
2. 确认 borrow 表出现一条「已借出」记录
3. DELETE /book/delete/{设备id} 删除该设备
4. 返回 `{"code":"200"}`，删除成功
5. 再查 book 表与 borrow 表

### 测试数据
设备：name=删除保护测试，bookNo=DEL-GUARD-001，nums=2，score=2
借阅：userName=删除测试，userPhone=13900000099，days=1

### 预期结果
设备存在未归还的借阅记录时应拒绝删除，提示「该设备有 1 条未归还记录，请先处理」

### 实际结果
删除成功。`book` 表中该设备已消失，`borrow` 表中记录仍为「已借出」，指向一个不存在的设备

### 影响
1. 借阅记录悬空，点「还设备」时 `update book set nums = nums + 1 where book_no = ?` 影响 0 行，不会报错但库存回补失效，设备凭空消失
2. 台账对不上：借阅总数 > 设备总数
3. 若后续做导出或统计，会出现找不到设备的借阅记录

### 根因分析
1. `BookService.deleteById` 只有一行 `bookMapper.deleteById(id)`，未查询 `borrow` 表是否存在 `status='已借出'` 且 `book_no` 匹配的记录
2. `borrow.book_no` 与 `book.book_no` 之间无外键约束
3. 前端删除只有 `el-popconfirm` 二次确认，无业务前置校验

### 修复建议
1. 删除前查未归还借阅数量，大于 0 则拒绝
2. 或改为逻辑删除，保留历史关联供借阅记录追溯
3. 数据库补外键或定期巡检「借阅记录指向不存在设备」的脏数据

### 附件
删除成功提示截图 + `select * from borrow where book_no='DEL-GUARD-001'` 仍为已借出、`select * from book` 已无该设备的对比截图
```

---

## BUG-016

**Issue**：[IL00PC](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IL00PC)

**标题**：`[P3][搜索] 搜索框输入 % 或 _ 返回全部记录，LIKE 通配符未转义`

**建议标签**：`P3` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / MySQL 8.0（库名 lab）/ 设备表共 53 条

### 前置条件
管理员已登录，设备列表可见 53 条共 6 页

### 复现步骤
1. 进入设备列表，名称搜索框输入 `%`，点【搜索】
2. 列表返回全部 53 条，分页显示 6 页
3. 换成 `_` 重复，同样返回 53 条
4. 换成 `'`、`"`、`\`，均返回 0 条且不报错
5. 输入不存在的名称 `不存在的设备XYZ`，返回 0 条（符合预期）

### 测试数据

| 搜索关键字 | 返回条数 | 说明 |
|---|---|---|
| （空） | 53 | 基线 |
| `不存在的设备XYZ` | 0 | 正常 |
| `%` | **53** | 通配符匹配全部 |
| `_` | **53** | 通配符匹配全部 |
| `'` | 0 | 无报错，预编译生效 |
| `"` | 0 | 无报错 |
| `\` | 0 | 被当作 LIKE 转义符吃掉 |

### 预期结果
按字面量匹配，`%` 与 `_` 只应命中名称中确实含这两个字符的记录（本库为 0 条）

### 实际结果
`%` 与 `_` 被当成 SQL LIKE 通配符，条件实际变为 `name like '%%%'` 与 `name like '%_%'`，命中全部 53 条

### 影响
1. 搜索名称中含 `%` 或 `_` 的设备（如「浓度50%」「接口A_01」）时返回全表，过滤形同失效
2. 借阅列表的 `bookName`、`userName` 两个条件同款写法，问题一致
3. **本条不属于 SQL 注入**：`'`、`"`、`\` 均未引发报错或全表返回，说明 `#{}` 预编译生效。上报时须避免与注入混淆
4. `\` 返回 0 是因为 MySQL 视其为 LIKE 转义符，导致无法按字面搜索含反斜杠的名称，属同族缺陷

### 根因分析
```xml
<!-- Book.xml:10-12 -->
<if test="name != null and name != ''">
    name like concat('%', #{ name }, '%')
</if>
```
`#{}` 是预编译占位符，参数值不会改变 SQL 结构（故无注入），但参数值**作为 LIKE 模式串的一部分**参与匹配，其中的 `%`、`_`、`\` 仍是元字符，未被转义。`Borrow.xml:9-17` 的 `bookName` 与 `userName` 两处写法相同。

### 修复建议
1. Service 层对关键字转义：`keyword.replace("\\","\\\\").replace("%","\\%").replace("_","\\_")`
2. 或 SQL 内 `<bind>` + `ESCAPE`：`name like concat('%', #{kw}, '%') escape '\\'`
3. 抽成公共 `LikeUtil.escape()`，避免设备、借阅、报修多处重复实现

### 附件
`%` 搜索返回 6 页全量数据的界面截图 + 五关键字返回条数对比表
```

---

## BUG-017

**Issue**：[IKZJJ9](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJ9)

**标题**：`[P2][登录] 登录接口响应体返回明文密码，前端整包存入 localStorage`

**建议标签**：`P2` `安全缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080 / MySQL 8.0（库名 lab）

### 前置条件
系统已部署，存在管理员账号 admin

### 复现步骤
1. POST /user/login，body `{"username":"admin","password":"admin"}`
2. 响应 `data` 中直接包含 `"password":"admin"` 与 `"email":"3102528743@qq.com"`
3. 浏览器正常登录后，F12 → Application → Local Storage → key `user`
4. 该 key 的值是完整用户 JSON，明文密码与邮箱均在其中

### 测试数据
用户名 admin / 密码 admin

### 预期结果
登录响应只返回 `token`、`nickname`、`role`、`menus` 等必要字段，`password` 不出现在任何响应体与前端存储中

### 实际结果
`password` 明文出现在响应体，并随 `res.data` 整体写入 localStorage；任何能打开 DevTools 的人都能直接读到

### 影响
1. 共用电脑场景：下一位使用者打开 DevTools 即可拿到上一位的明文密码，而用户常以同一密码注册其他系统，**可横向扩散**
2. 任何能执行 JS 的途径（浏览器插件、页面内 XSS、恶意扩展）都能一次性读走
3. `email` 同样泄露，可配合「找回密码」流程进一步利用
4. **加重项（代码分析结论，未做伪造实测）**：`JwtInterceptor` 以 `Algorithm.HMAC256(user.getPassword())` 作为签名密钥，即密码本身就是密钥。密码一旦泄露，即可离线伪造任意有效 token，无需知道服务端任何配置

### 根因分析
1. `UserController.login` 结尾为 `return Result.success(dto)`，直接把 `UserDTO` 整个序列化出参
2. `UserDTO`（13-22 行）包含 `private String password;`，无 `@JsonIgnore`、无 `@JsonProperty(access = WRITE_ONLY)`
3. `Login.vue:240` `localStorage.setItem("user", JSON.stringify(res.data))` 把整个响应对象落盘，未做字段挑拣
4. 缺少出参 VO 层，实体/DTO 与接口契约未分离

### 修复建议
1. 新增 `LoginVO`（token / id / username / nickname / role / menus / avatarUrl），禁止 password 出参
2. 或在 `UserDTO.password` 上加 `@JsonIgnore`（注意会同时影响入参反序列化，需改用 `@JsonProperty(access = WRITE_ONLY)`）
3. 前端只存 `token` 与展示用字段，不存整个响应体
4. JWT 签名密钥改为独立配置项（如 `jwt.secret`），不复用用户密码

### 附件
- Postman/curl 响应体截图，`password` 字段可见
- DevTools → Local Storage → user 的截图
```

---

## BUG-018

**Issue**：[IL00PD](https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IL00PD)

**标题**：`[P3][登录] 已登录仍可访问 /login 并重复登录，登出后 token 不失效`

**建议标签**：`P3` `功能缺陷` `安全缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / 前端 localhost:8080

### 前置条件
已成功登录并进入 /home

### 复现步骤
1. 登录成功后停留在首页
2. 地址栏手动输入 `http://localhost:8080/login` 回车
3. 页面正常渲染登录表单，未跳转、无「已登录」提示
4. 再次输入 admin/admin 登录，仍然成功
5. 连续调用两次 /user/login，对比返回的 token
6. 点右上角「退出」后，用退出前的 token 直接请求 /book/page

### 测试数据
用户名 admin / 密码 admin

### 预期结果
1. 已登录访问 /login 应重定向到首页
2. 重复登录应明确策略：要么踢掉旧会话，要么签发不同 token
3. 退出后旧 token 应立即失效

### 实际结果
1. /login 正常渲染，可重复登录
2. 两次登录返回的 token **字节级完全相同**
3. 退出仅清空前端 localStorage，服务端无任何吊销动作，旧 token 在 exp 到期前持续可用（实测同一 token 继续请求 /book/page 返回 code=200）

### 影响
1. 共享电脑上，前一位用户点「退出」后，残留 token 仍可被继续使用直到过期
2. 无法实现「退出所有设备」，账号在多地登录无法收敛
3. 已登录用户可无感重复登录，会话无隔离

### 根因分析
1. `router/index.js:77-90` 的 `beforeEach` 只做 `setPath` 与「路由未匹配」处理，**没有 token/登录态判断**，因此 /login 不做拦截
2. `Header.vue:121` 的 `logout()` 只 `commit("logout")`，而 store 中的 mutation 仅 `removeItem("user")`、`removeItem("menus")`、`router.push("/login")` 与 `resetRouter()`，**无后端调用**
3. `JwtInterceptor` 只做「解码 aud → 查用户 → 验签」，无黑名单、无 `jti`
4. token payload 仅含 `aud` 与 `exp`，同一秒内两次登录的 exp 相同，签名密钥又是固定的密码，故 token 完全一致

### 修复建议
1. 路由守卫补：`if (to.path === '/login' && localStorage.getItem('user')) return next('/home')`
2. 增加 `/user/logout` 接口，配合 Redis 维护 token 黑名单（或改用短 exp + refresh token）
3. JWT payload 增加随机 `jti`，保证每次登录 token 唯一，便于单点失效
4. 如需单点登录，登录时记录最新 jti，拦截器校验 jti 是否为当前有效值

### 附件
- 已登录状态下访问 /login 仍显示登录页的截图
- 两次登录 token 相同的对比输出
```

---

## BUG-019

**Issue**：IL0ZDR

**标题**：`[P2][借阅管理] 归还接口不传借阅记录 id 时静默返回成功，借阅状态永远停留在「已借出」`

**建议标签**：`P2` `功能缺陷`

**正文**：

```markdown
### 环境
Windows 11 / 后端 localhost:9090 / MySQL 8.0（库名 lab）

### 前置条件
1. 已取得管理员有效 token
2. 已通过 `POST /borrow/save` 借出一台设备，borrow 表存在 `status=已借出` 的记录

### 复现步骤
1. `POST /borrow/save`，body 传 `bookNo=FLOW-381204`、`userName=流程用户1204`、`userPhone=13800000002`、`score=1`、`days=7`
2. `GET /borrow/page?bookNo=FLOW-381204&pageNum=1&pageSize=10`，取得该借阅记录 `id`（本次为 38）
3. `POST /borrow/saveRetur`，body 传 bookName、bookNo、userName、userPhone、score、days、returnDate、realDate、status，**不传 id**
4. 观察响应体
5. `GET /borrow/page?bookNo=FLOW-381204` 查看该记录 status
6. `GET /borrow/pageRetur` 查看归还表有无新增

### 测试数据
标准码=FLOW-381204；借阅记录 id=38（归还请求中未传）；用户名=流程用户1204；实际归还日期=2026-12-07

### 预期结果
缺少 id 时应返回 400 并提示「借阅记录 id 不能为空」，拒绝本次归还，不写入任何记录

### 实际结果
1. 接口返回 `{"code":"200","msg":"","data":null}`
2. borrow 表该记录 `status` 仍为「已借出」
3. retur 表已新增一条记录，`real_date=2026-12-07`
4. 同一笔归还在两张表里状态矛盾，接口未给出任何错误提示

### 影响
1. 调用方（自动化脚本、第三方对接）漏传 id 时会得到「成功」的错误反馈，该借阅记录永久停留在「已借出」，无法通过归还流程关闭
2. 借阅列表与归还列表数据不一致，按 borrow 表统计「在借数量」会偏高
3. 属于「假成功」：错误被吞掉，只在核对数据时才暴露，排查成本高

### 根因分析
1. `BorrowService.saveRetur`（第 127 行）调用 `borrowMapper.updateStatus("已归还", obj.getId())`，未判空 `id`
2. `Borrow.xml:54-56` 为 `update borrow set status = #{status} where id = #{id}`，`id` 为 null 时影响 0 行，Java 侧未校验影响行数
3. `BorrowController.saveRetur` 无 `@Valid`，`Retur` 实体无 `@NotNull`
4. `BorrowList.vue:131` 为 `post("/borrow/saveRetur", row)`，传整行含 id，故界面不复现，只有接口直接调用才触发

### 修复建议
1. `Retur.id` 加 `@NotNull(message = "借阅记录 id 不能为空")`，Controller 参数加 `@Valid`
2. Service 层判断 `updateStatus` 的影响行数，为 0 时抛 `ServiceException("借阅记录不存在或已归还")`
3. 或改为按 `bookNo + status=已借出` 定位记录并先查后改，不依赖调用方传 id

### 附件
- 不带 id 调用 `/borrow/saveRetur` 的响应体（code=200）
- 调用前后 `/borrow/page` 与 `/borrow/pageRetur` 的状态对照
- 说明：无界面截图，从 UI 操作无法复现（前端始终传 id）
```

---

## 录入后的检查清单

- [x] 19 条 Issue 全部创建，标题带 `[P1]`/`[P2]`/`[P3]` 前缀，标签已打
- [x] BUG-005（IKYRZB）、BUG-006（IKYRZC）等 19 条的 Issue 编号已回填至 `缺陷清单.xlsx`「Issue 编号」列，全量对照见 `Issue编号对照.md`
- [x] README「后续可扩展」已说明 19 条缺陷全部建成 Gitee Issue，走 Open → 待修复 → 待回归 → Closed
- [ ] 抽查 2~3 条 Issue，确认链接可访问、正文与缺陷清单一致（待办）
