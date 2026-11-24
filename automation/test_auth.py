"""登录鉴权接口自动化测试。"""
import allure
from api_client import ApiClient, assert_code
from config import ADMIN_USERNAME, ADMIN_PASSWORD, CODE_SUCCESS, CODE_BAD_PARAM, CODE_BUSINESS_ERROR


@allure.feature("用户与鉴权")
@allure.story("登录接口")
class TestLogin:

    @allure.title("正确账号密码登录成功")
    def test_login_success(self):
        resp = ApiClient().post("/user/login", json={
            "username": ADMIN_USERNAME, "password": ADMIN_PASSWORD,
        })
        data = assert_code(resp, CODE_SUCCESS)
        user = data.get("data", {})
        assert user.get("token"), "登录成功但无 token"
        assert user.get("username") == ADMIN_USERNAME, "返回用户名不符"

    @allure.title("错误密码登录失败")
    def test_login_wrong_password(self):
        resp = ApiClient().post("/user/login", json={
            "username": ADMIN_USERNAME, "password": "definitely_wrong",
        })
        assert_code(resp, CODE_BUSINESS_ERROR, "用户名或者密码错误")

    @allure.title("用户名为空返回参数错误")
    def test_login_empty_username(self):
        resp = ApiClient().post("/user/login", json={"username": "", "password": "123"})
        assert_code(resp, CODE_BAD_PARAM, "参数错误")

    @allure.title("密码为空返回参数错误")
    def test_login_empty_password(self):
        resp = ApiClient().post("/user/login", json={"username": "admin", "password": ""})
        assert_code(resp, CODE_BAD_PARAM, "参数错误")

    @allure.title("不存在的用户登录失败")
    def test_login_unknown_user(self):
        resp = ApiClient().post("/user/login", json={
            "username": "no_such_user_xyz", "password": "123",
        })
        assert_code(resp, CODE_BUSINESS_ERROR, "用户名或者密码错误")

    @allure.title("SQL 注入式用户名不能登录且系统稳定")
    def test_login_sql_injection(self):
        resp = ApiClient().post("/user/login", json={
            "username": "admin' OR '1'='1", "password": "anything",
        })
        assert resp.status_code == 200, "注入请求导致 HTTP 异常"
        assert_code(resp, CODE_BUSINESS_ERROR)


@allure.feature("用户与鉴权")
@allure.story("鉴权拦截")
class TestAuthGuard:

    @allure.title("不带 token 访问受保护接口被拦截")
    def test_protected_without_token(self, anonymous):
        # /notice/page 受 JWT 拦截器保护；/user/** 在放行名单内，不能用于此测试
        resp = anonymous.get("/notice/page", params={"pageNum": 1, "pageSize": 10})
        body = assert_code(resp, "401")
        assert "token" in body.get("msg", ""), f"鉴权失败提示不符：{body}"

    @allure.title("携带合法 token 可访问受保护接口")
    def test_protected_with_token(self, api):
        resp = api.get("/notice/page", params={"pageNum": 1, "pageSize": 10})
        assert_code(resp, CODE_SUCCESS)

    @allure.title("伪造 token 访问受保护接口被拦截")
    def test_fake_token(self, anonymous):
        fake = ApiClient(token="this.is.a.fake.token")
        resp = fake.get("/notice/page", params={"pageNum": 1, "pageSize": 10})
        assert_code(resp, "401")
