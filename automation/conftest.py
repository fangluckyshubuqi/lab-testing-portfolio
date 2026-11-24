"""pytest 全局夹具：登录获取 token、提供已鉴权客户端。"""
import pytest
from api_client import ApiClient, assert_code
from config import ADMIN_USERNAME, ADMIN_PASSWORD, CODE_SUCCESS


@pytest.fixture(scope="session")
def admin_token():
    """会话级登录，仅登录一次，供所有用例复用。"""
    client = ApiClient()
    resp = client.post("/user/login", json={
        "username": ADMIN_USERNAME,
        "password": ADMIN_PASSWORD,
    })
    data = assert_code(resp, CODE_SUCCESS)
    token = data.get("data", {}).get("token")
    assert token, f"登录响应中未获取到 token：{data}"
    return token


@pytest.fixture(scope="session")
def api(admin_token):
    """已鉴权的 API 客户端。"""
    return ApiClient(token=admin_token)


@pytest.fixture
def anonymous():
    """未鉴权的 API 客户端，用于鉴权测试。"""
    return ApiClient()
