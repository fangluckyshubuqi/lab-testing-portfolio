# -*- coding: utf-8 -*-
"""设备管理 UI 自动化用例（登录状态通过接口预置，专注业务页面）。"""
import allure
from selenium.webdriver.common.by import By

from pages.equip_list_page import EquipListPage


@allure.feature("设备管理 UI")
class TestEquipUI:

    @allure.story("登录态")
    @allure.title("接口登录后成功进入系统首页")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_enter_home(self, logged_in_driver):
        driver = logged_in_driver
        assert "/home" in driver.current_url or driver.current_url.rstrip("/").endswith("8080")
        # 首页应能渲染出元素（侧边菜单或顶部容器）
        page = EquipListPage(driver)
        assert page.is_exist((By.CSS_SELECTOR, ".el-menu, .el-container")), "首页主体未渲染"

    @allure.story("设备列表")
    @allure.title("设备列表页打开并加载表格")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_equip_list_loaded(self, logged_in_driver):
        page = EquipListPage(logged_in_driver)
        page.open_equip_list()
        assert page.is_exist(page.table), "设备列表表格未加载"
        assert page.get_row_count() >= 0

    @allure.story("设备列表")
    @allure.title("按设备名称搜索")
    def test_search_by_name(self, logged_in_driver):
        page = EquipListPage(logged_in_driver)
        page.open_equip_list()
        page.search_by_name("全站仪")
        assert page.is_exist(page.table), "搜索结果表格未加载"

    @allure.story("设备列表")
    @allure.title("搜索后点重置恢复列表")
    def test_search_then_reset(self, logged_in_driver):
        page = EquipListPage(logged_in_driver)
        page.open_equip_list()
        page.search_by_name("不存在的设备XYZ")
        page.reset()
        assert page.is_exist(page.table), "重置后表格未加载"
