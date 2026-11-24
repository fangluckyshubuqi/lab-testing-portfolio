# -*- coding: utf-8 -*-
"""登录页 UI 自动化用例（只做元素与交互检查，不依赖验证码登录）。"""
import allure

from pages.login_page import LoginPage


@allure.feature("登录页 UI")
class TestLoginPageUI:

    @allure.story("页面元素")
    @allure.title("登录页六大元素显示齐全")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_page_elements(self, driver):
        page = LoginPage(driver)
        page.open_login_page()
        status = page.get_element_status()
        # 逐项断言，失败时能指出具体缺哪个
        for name, exists in status.items():
            assert exists, f"登录页元素缺失：{name}"

    @allure.story("页面交互")
    @allure.title("输入内容后用户名密码框值正确")
    def test_input_value(self, driver):
        page = LoginPage(driver)
        page.open_login_page()
        page.input_username("admin")
        page.input_password("admin")
        # 读取 input 的 value 属性校验
        assert page.find(page.username_input).get_attribute("value") == "admin"
        assert page.find(page.password_input).get_attribute("value") == "admin"

    @allure.story("页面跳转")
    @allure.title("点击立即注册跳转到注册页")
    def test_click_register(self, driver):
        page = LoginPage(driver)
        page.open_login_page()
        page.click_register()
        page.wait_url_contains("/register")
        assert "/register" in driver.current_url
