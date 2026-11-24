# -*- coding: utf-8 -*-
"""设备分类列表页（路由 /categoryList）"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class CategoryListPage(BasePage):
    search_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备名称']")
    search_button = (By.XPATH, "//button[contains(.,'搜索')]")
    reset_button = (By.XPATH, "//button[contains(.,'重置')]")
    table = (By.CSS_SELECTOR, ".el-table")
    table_rows = (By.CSS_SELECTOR, ".el-table__body-wrapper tbody tr")

    def open_page(self):
        self.open(WEB_URL + "/categoryList")
        self.find(self.table)

    def search_by_name(self, name):
        self.input(self.search_input, name)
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
