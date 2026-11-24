# -*- coding: utf-8 -*-
"""借阅与还设备 UI 自动化用例。"""
import time

import allure
import pytest

from pages.borrow_add_page import BorrowAddPage
from pages.borrow_list_page import BorrowListPage
from pages.retur_list_page import ReturListPage


@allure.feature("借阅还设备 UI")
class TestBorrowUI:

    @allure.story("借阅端到端")
    @allure.title("选设备+填用户信息借阅成功，并在借阅列表查到")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.critical
    def test_borrow_flow_end_to_end(self, logged_in_driver):
        """完整借阅流程：下拉选设备 -> 填用户 -> 提交 -> 到借阅列表搜索验证"""
        add = BorrowAddPage(logged_in_driver)
        add.open_page()
        add.select_first_device()
        assert add.get_selected_code(), "设备标准码未成功选中"

        user_name = "自动化借阅" + str(int(time.time()))[-4:]
        add.fill_user(user_name, "13900000001")
        add.click_submit()
        time.sleep(1)
        assert add.has_notify(), "借阅提交后未出现成功提示"

        # 端到端校验：借阅列表能查到这条记录
        lst = BorrowListPage(logged_in_driver)
        lst.open_page()
        lst.search_by_user(user_name)
        assert lst.get_row_count() >= 1, f"借阅列表中未查询到用户 {user_name} 的记录"

    @allure.story("借阅添加")
    @allure.title("借阅添加页字段显示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_borrow_add_fields(self, logged_in_driver):
        page = BorrowAddPage(logged_in_driver)
        page.open_page()
        status = page.get_field_status()
        for name, exists in status.items():
            assert exists, f"字段缺失：{name}"

    @allure.story("借阅添加")
    @allure.title("未选设备直接提交出现校验提示")
    def test_borrow_submit_without_device(self, logged_in_driver):
        page = BorrowAddPage(logged_in_driver)
        page.open_page()
        page.fill_user("自动化用户", "13800000000")
        page.click_submit()
        page.sleep(1)
        assert page.get_error_text(), "未选设备提交后未出现校验提示"

    @allure.story("借阅列表")
    @allure.title("借阅列表页加载并显示表格")
    def test_borrow_list_loaded(self, logged_in_driver):
        page = BorrowListPage(logged_in_driver)
        page.open_page()
        assert page.is_exist(page.table), "借阅列表表格未加载"

    @allure.story("借阅列表")
    @allure.title("借阅列表按用户名称搜索")
    def test_borrow_list_search_user(self, logged_in_driver):
        page = BorrowListPage(logged_in_driver)
        page.open_page()
        page.search_by_user("张三")
        assert page.is_exist(page.table), "搜索结果表格未加载"

    @allure.story("还设备")
    @allure.title("还设备列表页加载并显示表格")
    def test_retur_list_loaded(self, logged_in_driver):
        page = ReturListPage(logged_in_driver)
        page.open_page()
        assert page.is_exist(page.table), "还设备列表表格未加载"
        headers = page.get_header_texts()
        assert any("实际归还日期" in h for h in headers), f"表头缺少实际归还日期，实际：{headers}"

    @allure.story("还设备")
    @allure.title("还设备列表按设备名称搜索")
    def test_retur_list_search(self, logged_in_driver):
        page = ReturListPage(logged_in_driver)
        page.open_page()
        page.search_by_name("全站仪")
        assert page.is_exist(page.table), "搜索结果表格未加载"
