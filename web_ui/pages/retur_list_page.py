# -*- coding: utf-8 -*-
"""还设备列表页（路由 /returList）"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class ReturListPage(BasePage):
    name_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备名称']")
    code_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备标准码']")
    user_input = (By.CSS_SELECTOR, "input[placeholder='请输入用户名称']")
    search_button = (By.XPATH, "//button[contains(.,'搜索')]")
    reset_button = (By.XPATH, "//button[contains(.,'重置')]")
    table = (By.CSS_SELECTOR, ".el-table")
    table_rows = (By.CSS_SELECTOR, ".el-table__body-wrapper tbody tr")
    table_header = (By.CSS_SELECTOR, ".el-table__header-wrapper th")

    def open_page(self):
        self.open(WEB_URL + "/returList")
        self.find(self.table)

    def search_by_name(self, name):
        self.input(self.name_input, name)
        self.click(self.search_button)
        self.sleep(1)

    def reset(self):
        self.click(self.reset_button)
        self.sleep(1)

    def search_by_user(self, user):
        """按用户名称搜索归还记录"""
        self.input(self.user_input, user)
        self.click(self.search_button)
        self.sleep(1)

    def get_row_count(self):
        try:
            return len(self.find_all(self.table_rows))
        except Exception:
            return 0

    def get_header_texts(self):
        """获取表头文字，便于断言字段齐全"""
        return [th.text for th in self.find_all(self.table_header)]
