# -*- coding: utf-8 -*-
"""设备报修页（路由 /goods）"""
from selenium.webdriver.common.by import By

from base.base_page import BasePage
from config import WEB_URL


class GoodsPage(BasePage):
    search_input = (By.CSS_SELECTOR, "input[placeholder='请输入名称']")
    search_button = (By.XPATH, "//button[contains(.,'搜索')]")
    reset_button = (By.XPATH, "//button[contains(.,'重置')]")
    create_button = (By.XPATH, "//button[contains(.,'创建报修单')]")
    table = (By.CSS_SELECTOR, ".el-table")
    table_rows = (By.CSS_SELECTOR, ".el-table__body-wrapper tbody tr")
    audit_pass_button = (By.XPATH, "//button[contains(.,'审核通过')]")
    # 创建报修单弹窗
    dialog = (By.CSS_SELECTOR, ".el-dialog")
    dialog_name_input = (By.XPATH, "//label[contains(text(),'物品名称')]/following-sibling::div//input")
    dialog_confirm = (By.XPATH, "//div[contains(@class,'el-dialog')]//button[contains(.,'确 定') or contains(.,'确定')]")

    def open_page(self):
        self.open(WEB_URL + "/goods")
        self.find(self.table)

    def get_page_element_status(self):
        return {
            "名称搜索框": self.is_exist(self.search_input),
            "搜索按钮": self.is_exist(self.search_button),
            "创建报修单按钮": self.is_exist(self.create_button),
            "报修表格": self.is_exist(self.table),
        }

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

    def click_create(self):
        """点击创建报修单，等待弹窗出现"""
        self.click(self.create_button)
        self.sleep(1.5)

    def is_dialog_open(self):
        """弹窗是否真正打开（用内部输入框可见性判断）"""
        return self.is_visible(self.dialog_name_input)

    def fill_dialog_name(self, name):
        self.input(self.dialog_name_input, name)

    def click_dialog_confirm(self):
        self.click(self.dialog_confirm)
