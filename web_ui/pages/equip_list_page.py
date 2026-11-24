# -*- coding: utf-8 -*-
"""设备列表页面对象类（对应路由 /equipList）。"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class EquipListPage(BasePage):
    # ---------- 元素定位 ----------
    name_search_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备名称']")
    code_search_input = (By.CSS_SELECTOR, "input[placeholder='请输入设备标准码']")
    search_button = (By.XPATH, "//button[contains(.,'搜索')]")
    reset_button = (By.XPATH, "//button[contains(.,'重置')]")
    table = (By.CSS_SELECTOR, ".el-table")
    table_rows = (By.CSS_SELECTOR, ".el-table__body-wrapper tbody tr")

    # ---------- 页面动作 ----------
    def open_equip_list(self):
        self.open(WEB_URL + "/equipList")
        self.wait_table_loaded()

    def wait_table_loaded(self):
        """等待表格加载出来"""
        self.find(self.table)

    def search_by_name(self, name):
        self.input(self.name_search_input, name)
        self.click(self.search_button)
        self.sleep(1)

    def search_by_code(self, code):
        self.input(self.code_search_input, code)
        self.click(self.search_button)
        self.sleep(1)

    def reset(self):
        self.click(self.reset_button)
        self.sleep(1)

    def get_row_count(self):
        """获取表格当前行数"""
        try:
            return len(self.find_all(self.table_rows))
        except Exception:
            return 0

    def get_first_row_text(self):
        """获取第一行文本，便于断言搜索结果"""
        rows = self.find_all(self.table_rows)
        return rows[0].text if rows else ""

    def get_available_count(self, book_no):
        """按标准码搜索，返回该设备当前可用数量（表格第 9 列）"""
        self.input(self.code_search_input, book_no)
        self.click(self.search_button)
        self.sleep(1)
        rows = self.find_all(self.table_rows)
        if not rows:
            return None
        tds = rows[0].find_elements(By.TAG_NAME, "td")
        if len(tds) < 9:
            return None
        text = tds[8].text.strip()
        return int(text) if text.isdigit() else None
