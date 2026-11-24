# -*- coding: utf-8 -*-
"""设备报修 UI 自动化用例。"""
import allure

from pages.goods_page import GoodsPage


@allure.feature("设备报修 UI")
class TestGoodsUI:

    @allure.story("页面元素")
    @allure.title("报修页元素显示齐全")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_page_elements(self, logged_in_driver):
        page = GoodsPage(logged_in_driver)
        page.open_page()
        status = page.get_page_element_status()
        for name, exists in status.items():
            assert exists, f"元素缺失：{name}"

    @allure.story("查询")
    @allure.title("报修列表按名称搜索")
    def test_search_by_name(self, logged_in_driver):
        page = GoodsPage(logged_in_driver)
        page.open_page()
        page.search_by_name("全站仪")
        assert page.is_exist(page.table), "搜索结果表格未加载"

    @allure.story("创建报修单")
    @allure.title("点击创建报修单弹出对话框")
    def test_open_create_dialog(self, logged_in_driver):
        page = GoodsPage(logged_in_driver)
        page.open_page()
        page.click_create()
        assert page.is_dialog_open(), "创建报修单对话框未弹出"
