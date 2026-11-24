"""用户管理接口自动化测试：分页、查询、增改删、导入导出。"""
import allure
from api_client import ApiClient, assert_code
from config import CODE_SUCCESS


@allure.feature("用户管理")
@allure.story("分页与查询")
class TestUserQuery:

    @allure.title("分页查询用户列表")
    def test_page(self, api):
        resp = api.get("/user/page", params={"pageNum": 1, "pageSize": 10})
        data = assert_code(resp, CODE_SUCCESS)["data"]
        assert isinstance(data.get("records"), list), "分页 records 非列表"
        assert len(data["records"]) <= 10, "返回条数超过 pageSize"
        assert "total" in data, "分页缺少 total"

    @allure.title("按用户名条件查询")
    def test_page_by_username(self, api):
        resp = api.get("/user/page", params={
            "pageNum": 1, "pageSize": 10, "username": "zhang",
        })
        data = assert_code(resp, CODE_SUCCESS)["data"]
        assert all("zhang" in (r.get("username") or "") for r in data["records"]), \
            "模糊查询结果包含不匹配记录"

    @allure.title("查询全部用户")
    def test_find_all(self, api):
        resp = api.get("/user")
        data = assert_code(resp, CODE_SUCCESS)["data"]
        assert isinstance(data, list)

    @allure.title("按 ID 查询用户")
    def test_find_one(self, api):
        resp = api.get("/user/1")
        data = assert_code(resp, CODE_SUCCESS)["data"]
        assert data and data.get("id") == 1


@allure.feature("用户管理")
@allure.story("增删改")
class TestUserCrud:

    @allure.title("新增用户并在之后清理")
    def test_create_and_delete(self, api):
        payload = {
            "username": "qa_auto_user",
            "password": "123",
            "nickname": "自动化创建",
            "email": "qa_auto@test.com",
            "role": "ROLE_STUDENT",
        }
        # 新增
        resp = api.post("/user", json=payload)
        assert_code(resp, CODE_SUCCESS)
        # 查询定位
        resp = api.get("/user/username/qa_auto_user")
        created = assert_code(resp, CODE_SUCCESS)["data"]
        assert created and created.get("id"), "新增后未查到用户"
        uid = created["id"]
        # 清理，避免污染测试数据
        resp = api.delete(f"/user/{uid}")
        assert_code(resp, CODE_SUCCESS)

    @allure.title("更新用户信息（自包含：先建后改后删）")
    def test_update(self, api):
        # 自建前置数据，避免依赖其他用例，保证可单独运行
        api.post("/user", json={
            "username": "qa_update_user", "password": "123",
            "nickname": "更新前", "email": "qa_update@test.com",
            "role": "ROLE_STUDENT",
        })
        resp = api.get("/user/username/qa_update_user")
        user = assert_code(resp, CODE_SUCCESS)["data"]
        assert user and user.get("id"), "前置用户创建失败"
        uid = user["id"]
        try:
            user["nickname"] = "自动化更新"
            resp = api.post("/user", json=user)
            assert_code(resp, CODE_SUCCESS)
            resp = api.get(f"/user/{uid}")
            assert assert_code(resp, CODE_SUCCESS)["data"]["nickname"] == "自动化更新"
        finally:
            # 无论断言是否通过都清理，避免污染数据库
            api.delete(f"/user/{uid}")

    @allure.title("删除不存在的用户不报错")
    def test_delete_nonexistent(self, api):
        resp = api.delete("/user/99999999")
        assert_code(resp, CODE_SUCCESS)
