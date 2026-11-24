# -*- coding: utf-8 -*-
"""设备分类 UI 自动化用例（分类添加 + 分类列表）。"""
import allure

from pages.category_add_page import CategoryAddPage
from pages.category_list_page import CategoryListPage


@allure.feature("设备分类 UI")
class TestCategoryUI:

    @allure.story("分类添加")
    @allure.title("分类添加页字段显示")
    def test_category_add_fields(self, logged_in_driver):
        page = CategoryAddPage(logged_in_driver)
        page.open_page()
        assert page.is_exist(page.name_input), "名称输入框不存在"
        assert page.is_exist(page.remark_input), "备注输入框不存在"
        assert page.is_exist(page.submit_button), "提交按钮不存在"

    @allure.story("分类添加")
    @allure.title("填写名称和备注提交成功")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_category_add_success(self, logged_in_driver):
        page = CategoryAddPage(logged_in_driver)
        page.open_page()
        page.fill_name("自动化分类A")
        page.fill_remark("UI自动化创建")
        page.click_submit()
        assert page.has_notify(), "提交后未出现成功提示"

    @allure.story("分类列表")
    @allure.title("分类列表页加载并显示表格")
    def test_category_list_loaded(self, logged_in_driver):
        page = CategoryListPage(logged_in_driver)
        page.open_page()
        assert page.is_exist(page.table), "分类列表表格未加载"

    @allure.story("分类列表")
    @allure.title("分类列表按名称搜索")
    def test_category_list_search(self, logged_in_driver):
        page = CategoryListPage(logged_in_driver)
        page.open_page()
        page.search_by_name("全站仪")
        assert page.is_exist(page.table), "搜索结果表格未加载"
