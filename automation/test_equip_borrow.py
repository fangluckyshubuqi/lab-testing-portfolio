"""设备与借还接口自动化测试。"""
import allure
from api_client import ApiClient, assert_code
from config import CODE_SUCCESS


@allure.feature("设备管理")
@allure.story("设备查询")
class TestEquip:

    @allure.title("设备分页查询")
    def test_equip_page(self, api):
        resp = api.get("/equip/page", params={
            "etype": "", "pageNum": 1, "pageSize": 10,
        })
        data = assert_code(resp, CODE_SUCCESS)["data"]
        assert isinstance(data.get("records"), list)

    @allure.title("查询全部设备")
    def test_equip_all(self, api):
        resp = api.get("/equip")
        assert isinstance(assert_code(resp, CODE_SUCCESS)["data"], list)

    @allure.title("设备台账分页")
    def test_book_page(self, api):
        resp = api.get("/book/page", params={"pageNum": 1, "pageSize": 10})
        assert_code(resp, CODE_SUCCESS)

    @allure.title("查询不存在设备返回空")
    def test_equip_not_found(self, api):
        resp = api.get("/equip/99999999")
        assert_code(resp, CODE_SUCCESS)


@allure.feature("借还管理")
@allure.story("借还流程")
class TestBorrow:

    @allure.title("借用记录分页")
    def test_borrow_page(self, api):
        resp = api.get("/borrow/page", params={"pageNum": 1, "pageSize": 10})
        assert_code(resp, CODE_SUCCESS)

    @allure.title("归还记录分页")
    def test_return_page(self, api):
        resp = api.get("/borrow/pageRetur", params={"pageNum": 1, "pageSize": 10})
        assert_code(resp, CODE_SUCCESS)

    @allure.title("借还统计图表数据")
    def test_line_charts(self, api):
        resp = api.get("/borrow/lineCharts/7")
        assert_code(resp, CODE_SUCCESS)


@allure.feature("统计看板")
@allure.story("Echarts")
class TestEcharts:

    @allure.title("成员统计数据")
    def test_members(self, api):
        resp = api.get("/echarts/members")
        assert_code(resp, CODE_SUCCESS)
