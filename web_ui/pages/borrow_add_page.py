# -*- coding: utf-8 -*-
"""借阅添加页（路由 /borrowAdd）"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from base.base_page import BasePage
from config import WEB_URL


class BorrowAddPage(BasePage):
    # 用户名称/联系方式没有 placeholder，用 label 定位
    user_name_input = (By.XPATH, "//label[contains(text(),'用户名称')]/following-sibling::div//input")
    user_phone_input = (By.XPATH, "//label[contains(text(),'用户联系方式')]/following-sibling::div//input")
    select_code = (By.CSS_SELECTOR, ".el-select")
    dropdown_item = (By.CSS_SELECTOR, ".el-select-dropdown__item")
    book_name_input = (By.XPATH, "//label[contains(text(),'设备名称')]/following-sibling::div//input")
    submit_button = (By.XPATH, "//button[contains(.,'提交')]")
    form_error = (By.CSS_SELECTOR, ".el-form-item__error")
    notify = (By.CSS_SELECTOR, ".el-notification, .el-message")

    def open_page(self):
        self.open(WEB_URL + "/borrowAdd")

    def get_field_status(self):
        return {
            "设备标准码下拉": self.is_exist(self.select_code),
            "用户名称": self.is_exist(self.user_name_input),
            "用户联系方式": self.is_exist(self.user_phone_input),
            "提交按钮": self.is_exist(self.submit_button),
        }

    def select_first_device(self):
        """打开设备下拉并选中第一项（el-select 交互）"""
        self.click(self.select_code)
        self.sleep(0.8)
        # 只取"可见"的下拉项，避免点到其他隐藏下拉的选项
        items = [el for el in self.driver.find_elements(*self.dropdown_item) if el.is_displayed()]
        assert items, "设备标准码下拉列表为空（可能设备数据未加载）"
        items[0].click()
        self.sleep(1)

    def select_device_by_code(self, code):
        """按标准码精确选中设备，成功返回 True"""
        self.click(self.select_code)
        self.sleep(0.8)
        items = [el for el in self.driver.find_elements(*self.dropdown_item) if el.is_displayed()]
        for it in items:
            if code in it.text:
                it.click()
                self.sleep(1)
                return True
        return False

    def get_selected_code(self):
        """读取下拉当前选中值（el-select 的选中值在 input 的 value 属性里）"""
        try:
            return self.find((By.CSS_SELECTOR, ".el-select input")).get_attribute("value")
        except Exception:
            return ""

    def get_book_name(self):
        """读取自动带出的设备名称"""
        try:
            return self.find(self.book_name_input).get_attribute("value")
        except Exception:
            return ""

    def fill_user(self, name, phone):
        self.input(self.user_name_input, name)
        self.input(self.user_phone_input, phone)

    def click_submit(self):
        self.click(self.submit_button)

    def get_error_text(self):
        try:
            return self.find(self.form_error).text
        except Exception:
            return ""

    def has_notify(self):
        return self.is_exist(self.notify)

    def get_notify_text(self):
        try:
            return self.find(self.notify).text
        except Exception:
            return ""
