# -*- coding: utf-8 -*-
"""项目配置：地址、账号、超时。切换环境只改这里。"""
import os

# 项目根路径（跨系统通用写法）
PATH = os.path.dirname(os.path.abspath(__file__))

# 被测系统地址
WEB_URL = "http://localhost:8080"      # 前端
API_URL = "http://localhost:9090"      # 后端接口

# 测试账号（来自 sys_user 表，密码明文）
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin"

# 元素等待超时（秒）
TIMEOUT = 10

# Chrome 驱动路径（本机 Chrome 157，从国内镜像下载的匹配版本）
CHROMEDRIVER_PATH = os.path.join(PATH, "drivers", "chromedriver-win64", "chromedriver.exe")
