# -*- coding: utf-8 -*-
"""借阅列表页（路由 /borrowList）"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class BorrowListPage(BasePage):
    name_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备名称']")
    code_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备标准码']")
    user_input = (By.CSS_SELECTOR, "input[placeholder='请输入用户名称']")
    search_button = (By.XPATH, "//button[contains(.,'搜索')]")
    reset_button = (By.XPATH, "//button[contains(.,'重置')]")
    table = (By.CSS_SELECTOR, ".el-table")
    table_rows = (By.CSS_SELECTOR, ".el-table__body-wrapper tbody tr")
    return_button = (By.XPATH, "//button[contains(.,'还设备')]")
    notify = (By.CSS_SELECTOR, ".el-notification, .el-message")

    def open_page(self):
        self.open(WEB_URL + "/borrowList")
        self.find(self.table)

    def search_by_name(self, name):
        self.input(self.name_input, name)
        self.click(self.search_button)
        self.sleep(1)

    def search_by_user(self, user):
        self.input(self.user_input, user)
        self.click(self.search_button)
        self.sleep(1)

    def reset(self):
        self.click(self.reset_button)
        self.sleep(1)

    def get_row_count(self):
        try:
            return len(self.find_all(self.table_rows))
        except Exception:
            return 0

    def click_return_first(self):
        """点击第一行的【还设备】按钮（仅已借出记录有此按钮）"""
        self.click(self.return_button)
        self.sleep(1.5)

    def has_return_button(self):
        return self.is_exist(self.return_button)

    def has_notify(self):
        return self.is_exist(self.notify)

    def get_notify_text(self):
        try:
            return self.find(self.notify).text
        except Exception:
            return ""
