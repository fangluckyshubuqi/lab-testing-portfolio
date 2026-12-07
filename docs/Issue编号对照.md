# Issue 编号对照

> 缺陷清单与仓库 Issue 的对应关系，按优先级排列。
> Gitee 每个账号每天限发 5 条 Issue，未建完的条目次日继续补录，已建的会自动跳过。

| 缺陷编号 | Issue | 标题 |
|---|---|---|
| BUG-002 | IKYRZ9 | [P1][设备管理] 可用数量大于总数量时仍可添加成功，数据逻辑矛盾 |
| BUG-003 | IKYRZA | [P1][设备管理] 上传 .txt 等非图片文件仍可添加成功，缺少格式白名单 |
| BUG-005 | IKYRZB | [P1][借阅管理] 借阅成功后设备可用数量未扣减，同一设备可无限超借 |
| BUG-006 | IKYRZC | [P1][登录鉴权] 邮箱验证码登录完全不可用：发码接口被拦截 401，邮件服务认证失败 550 |
| BUG-007 | IKYRZD | [P1][设备管理] 数量校验被 parseInt 吞掉，1.5 可入库、非数字提交后界面无任何提示 |
| BUG-008 | IKYV3A | [P1][设备管理] /book/save 接口无任何服务端校验，绕过前端即可写入非法数据 |
| BUG-011 | IKYV3C | [P1][设备管理] 图片上传地址硬编码为外部服务器，本机部署后上传必然失败，列表图片全部「加载失败」 |
| BUG-001 | IKYV3E | [P2][设备管理] 数量为 0 的设备可以添加成功，缺少下限校验 |
| BUG-009 | IKYV3F | [P2][设备分类] 分类名称可重复、超长触发 HTTP 500，且界面无任何提示 |
| BUG-012 | IKYV3G | [P2][设备管理] 出厂日期用字符串存储且无格式校验，`2022-13-45` 可原样入库 |
| BUG-013 | IKZJJ7 | [P2][设备分类] 删除含子分类的父节点不校验、不级联，子分类变成无法管理的孤儿数据 |
| BUG-015 | IKZJJ8 | [P2][设备管理] 删除设备不校验未归还借阅，借阅记录悬空、库存凭空消失 |
| BUG-017 | IKZJJ9 | [P2][登录] 登录接口响应体返回明文密码，前端整包存入 localStorage |
| BUG-019 | IL0ZDR | [P2][借阅管理] 归还接口不传借阅记录 id 时静默返回成功，借阅状态永远停留在「已借出」 |
| BUG-004 | IKZJJA | [P3][设备管理] 数量输入非数字时无任何错误提示，用户无法感知失败原因 |
| BUG-010 | IKZJJB | [P3][设备管理] 标准码重复时提示「数据插入错误」，无法指导用户修正 |
| BUG-014 | IL00PB | [P3][借阅管理] 已归还的记录仍显示「已过期」「即将到期」红色标签 |
| BUG-016 | IL00PC | [P3][搜索] 搜索框输入 % 或 _ 返回全部记录，LIKE 通配符未转义 |
| BUG-018 | IL00PD | [P3][登录] 已登录仍可访问 /login 并重复登录，登出后 token 不失效 |

## 链接

- BUG-002 IKYRZ9 https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZ9
- BUG-003 IKYRZA https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZA
- BUG-005 IKYRZB https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZB
- BUG-006 IKYRZC https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZC
- BUG-007 IKYRZD https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYRZD
- BUG-008 IKYV3A https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3A
- BUG-011 IKYV3C https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3C
- BUG-001 IKYV3E https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3E
- BUG-009 IKYV3F https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3F
- BUG-012 IKYV3G https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKYV3G
- BUG-013 IKZJJ7 https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJ7
- BUG-015 IKZJJ8 https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJ8
- BUG-017 IKZJJ9 https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJ9
- BUG-004 IKZJJA https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJA
- BUG-010 IKZJJB https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IKZJJB
- BUG-014 IL00PB https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IL00PB
- BUG-016 IL00PC https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IL00PC
- BUG-018 IL00PD https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IL00PD
- BUG-019 IL0ZDR https://gitee.com/fang-zihan-luckey/lab-testing-portfolio/issues/IL0ZDR
