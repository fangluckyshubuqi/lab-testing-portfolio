# -*- coding: utf-8 -*-
"""登录页面对象类。

说明：本项目登录页有前端图形验证码（Identify 组件，验证码由前端生成、前端比对），
自动化直接操作登录按钮会因验证码失败。因此：
  - 本类负责「登录页 UI 元素」的检查（不需要真登录）；
  - 真正进入系统请使用 conftest.py 里的 logged_in_driver（接口登录 + 注入 token 跳过验证码）。
这是企业 UI 自动化的常见做法：UI 层专注业务页面，登录用接口预置状态。
"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class LoginPage(BasePage):
    # ---------- 元素定位 ----------
    # 账号密码 Tab 内第一个 input 是用户名，第二个是密码
    username_input = (By.XPATH, "(//form//input)[1]")
    password_input = (By.XPATH, "(//form//input)[2]")
    code_input = (By.CSS_SELECTOR, "input[placeholder='请输入验证码']")
    login_button = (By.XPATH, "//button[contains(.,'登录')]")
    register_link = (By.XPATH, "//a[contains(text(),'立即注册')]")
    find_pwd_button = (By.XPATH, "//button[contains(.,'找回密码')]")

    # ---------- 页面动作 ----------
    def open_login_page(self):
        """打开登录页"""
        self.open(WEB_URL + "/login")

    def get_element_status(self):
        """返回登录页各元素的显示状态，供用例断言"""
        return {
            "用户名输入框": self.is_exist(self.username_input),
            "密码输入框": self.is_exist(self.password_input),
            "验证码输入框": self.is_exist(self.code_input),
            "登录按钮": self.is_exist(self.login_button),
            "立即注册链接": self.is_exist(self.register_link),
            "找回密码按钮": self.is_exist(self.find_pwd_button),
        }

    def input_username(self, username):
        self.input(self.username_input, username)

    def input_password(self, password):
        self.input(self.password_input, password)

    def input_code(self, code):
        self.input(self.code_input, code)

    def click_login(self):
        self.click(self.login_button)

    def click_register(self):
        self.click(self.register_link)

    def click_find_pwd(self):
        self.click(self.find_pwd_button)
