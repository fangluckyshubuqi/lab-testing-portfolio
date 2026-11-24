# -*- coding: utf-8 -*-
"""设备添加 UI 自动化用例（含数据驱动）。"""
import time

import allure
import pytest

from pages.equip_add_page import EquipAddPage
from tools import read_json

# 从 data/equip_data.json 读取多组数据，供参数化
EQUIP_DATA = read_json("equip_data.json", keys=["name", "book_no", "nums"])


@allure.feature("设备添加 UI")
class TestEquipAddUI:

    @allure.story("页面字段")
    @allure.title("设备添加页字段显示齐全")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_fields_displayed(self, logged_in_driver):
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        status = page.get_field_status()
        for name, exists in status.items():
            assert exists, f"字段缺失：{name}"

    @allure.story("必填校验")
    @allure.title("必填项为空提交失败并提示")
    def test_submit_empty_show_error(self, logged_in_driver):
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        page.click_submit()
        time.sleep(1)
        error = page.get_error_text()
        assert error, "必填项为空提交后未出现校验提示"

    @allure.story("新增成功")
    @allure.title("填写必填项提交成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.critical
    def test_submit_success(self, logged_in_driver):
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        unique_code = "AUTO-" + str(int(time.time()))[-6:]
        page.fill_form("自动化设备" + unique_code[-4:], unique_code, "3")
        page.click_submit()
        time.sleep(1)
        assert page.has_notify(), "提交后未出现成功提示"

    @allure.story("数据驱动")
    @allure.title("数据驱动新增设备：{name}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("name,book_no,nums", EQUIP_DATA)
    def test_submit_success_data_driven(self, logged_in_driver, name, book_no, nums):
        """用 json 里的多组数据循环执行新增，验证不同数据都能提交成功"""
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        # 加时间戳后缀，保证每次运行标准码不冲突
        suffix = str(int(time.time() * 1000))[-5:]
        page.fill_form(f"{name}{suffix}", f"{book_no}-{suffix}", nums)
        page.click_submit()
        time.sleep(1)
        assert page.has_notify(), f"数据 [{name}] 提交后未出现成功提示"
