# -*- coding: utf-8 -*-
"""设备分类添加页（路由 /categoryAdd）"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class CategoryAddPage(BasePage):
    name_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备名称']")
    remark_input = (By.CSS_SELECTOR, "input[placeholder='请输入备注']")
    submit_button = (By.XPATH, "//button[contains(.,'提交')]")
    notify = (By.CSS_SELECTOR, ".el-notification, .el-message")

    def open_page(self):
        self.open(WEB_URL + "/categoryAdd")

    def fill_name(self, name):
        self.input(self.name_input, name)

    def fill_remark(self, remark):
        self.input(self.remark_input, remark)

    def click_submit(self):
        self.click(self.submit_button)

    def has_notify(self):
        return self.is_exist(self.notify)
