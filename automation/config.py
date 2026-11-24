"""环境配置：支持通过环境变量覆盖，方便切换测试/预发环境。"""
import os

# 后端服务地址
BASE_URL = os.getenv("BASE_URL", "http://localhost:9090")

# 测试账号（来自 sql/lab.sql 的 sys_user 表，密码为明文）
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin")

# 请求超时（秒）
TIMEOUT = 10

# 统一返回码
CODE_SUCCESS = "200"
CODE_BAD_PARAM = "400"
CODE_UNAUTHORIZED = "401"
CODE_SERVER_ERROR = "500"
CODE_BUSINESS_ERROR = "600"
