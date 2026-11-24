# -*- coding: utf-8 -*-
"""设备添加页（路由 /equipAdd）"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class EquipAddPage(BasePage):
    name_input = (By.CSS_SELECTOR, "input[placeholder='请输入名称']")
    desc_input = (By.CSS_SELECTOR, "textarea[placeholder='请输入描述']")
    author_input = (By.CSS_SELECTOR, "input[placeholder='请输入负责老师']")
    publisher_input = (By.CSS_SELECTOR, "input[placeholder='请输入厂商']")
    book_no_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备标准码']")
    nums_input = (By.CSS_SELECTOR, "input[placeholder='请输入数量']")
    submit_button = (By.XPATH, "//button[contains(.,'提交')]")
    form_error = (By.CSS_SELECTOR, ".el-form-item__error")
    notify = (By.CSS_SELECTOR, ".el-notification, .el-message")

    def open_page(self):
        self.open(WEB_URL + "/equipAdd")

    def get_field_status(self):
        """返回各字段是否存在，供用例断言"""
        return {
            "名称": self.is_exist(self.name_input),
            "描述": self.is_exist(self.desc_input),
            "负责老师": self.is_exist(self.author_input),
            "厂商": self.is_exist(self.publisher_input),
            "设备标准码": self.is_exist(self.book_no_input),
            "数量": self.is_exist(self.nums_input),
            "提交按钮": self.is_exist(self.submit_button),
        }

    def fill_form(self, name, book_no, nums):
        self.input(self.name_input, name)
        self.input(self.book_no_input, book_no)
        self.input(self.nums_input, nums)

    def click_submit(self):
        self.click(self.submit_button)

    def get_error_text(self):
        """获取第一个表单校验错误提示"""
        try:
            return self.find(self.form_error).text
        except Exception:
            return ""

    def has_notify(self):
        return self.is_exist(self.notify)
