# -*- coding: utf-8 -*-
"""已知缺陷的自动化固化用例（自动化发现并跟踪 bug 的标准做法）。

原理：
    把"正确的预期"写进断言。系统当前有缺陷 => 断言必然失败 => 用 @pytest.mark.xfail 标记为
    "预期失败"，报告里显示为 xfailed（已知缺陷），不污染通过率。
    一旦开发修复了缺陷 => 用例通过 => 变成 XPASS(strict) 失败，正好提醒我们"该去掉 xfail 标记了"。

这是行业里用自动化管理缺陷的常见做法：
    自动化负责"持续复现"缺陷，人负责"提单和跟踪"。
"""
import os
import time

import allure
import pytest
from selenium.webdriver.common.by import By

from config import PATH
from pages.equip_add_page import EquipAddPage


@allure.feature("已知缺陷固化（自动化复现）")
@allure.story("设备添加缺陷")
class TestKnownDefects:

    @allure.title("BUG-001：数量为0应拦截，实际提交成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.xfail(reason="已知缺陷 BUG-001：数量为0可添加成功，未做数量>0校验", strict=True)
    def test_bug001_zero_quantity_should_be_rejected(self, logged_in_driver):
        """预期：数量=0 应被拦截（不出现成功提示）；实际：提交成功"""
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        code = "BUG-A" + str(int(time.time()))[-5:]
        page.fill_form("缺陷验证数量0", code, "0")
        page.click_submit()
        time.sleep(1)
        assert not page.has_notify(), "【BUG-001】数量为0竟然提交成功，缺少数量>0校验"

    @allure.title("BUG-002：可用数量大于数量应拦截，实际提交成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.xfail(reason="已知缺陷 BUG-002：可用数量大于数量仍可添加成功，缺少联动校验", strict=True)
    def test_bug002_available_gt_total_should_be_rejected(self, logged_in_driver):
        """预期：可用数量(1) > 数量(0) 应被拦截；实际：提交成功"""
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        code = "BUG-B" + str(int(time.time()))[-5:]
        page.fill_form("缺陷验证数量矛盾", code, "0")
        # 可用数量控件默认值就是 1，保持默认即构成 可用1 > 数量0
        page.click_submit()
        time.sleep(1)
        assert not page.has_notify(), "【BUG-002】可用数量大于数量竟然提交成功，缺少联动校验"

    @allure.title("BUG-004：数量输入非数字应明确提示，实际无提示")
    @pytest.mark.xfail(reason="已知缺陷 BUG-004：数量输入abc无错误提示，用户体验缺陷", strict=True)
    def test_bug004_non_numeric_should_show_error(self, logged_in_driver):
        """预期：数量填 abc 应出现数字校验提示；实际：无提示也不提交"""
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        code = "BUG-D" + str(int(time.time()))[-5:]
        page.fill_form("缺陷验证非数字", code, "abc")
        page.click_submit()
        time.sleep(1)
        error = page.get_error_text()
        assert error, "【BUG-004】数量输入 abc 未给出任何校验提示"

    @allure.title("BUG-003：上传txt非图片文件应被拦截，实际上传成功")
    @pytest.mark.xfail(reason="已知缺陷 BUG-003：上传 .txt 非图片文件仍可添加成功，缺少格式白名单", strict=True)
    def test_bug003_non_image_upload_should_be_rejected(self, logged_in_driver):
        """预期：上传 .txt 应被拦截；实际：上传成功并可提交"""
        page = EquipAddPage(logged_in_driver)
        page.open_page()
        txt_path = os.path.join(PATH, "data", "test_upload.txt")
        code = "BUG-C" + str(int(time.time()))[-5:]
        page.fill_form("缺陷验证上传txt", code, "2")
        # 直接给 file 类型 input 赋值，触发 el-upload 上传
        file_input = logged_in_driver.find_element(By.CSS_SELECTOR, "input[type='file']")
        file_input.send_keys(txt_path)
        time.sleep(2)
        page.click_submit()
        time.sleep(1)
        assert not page.has_notify(), "【BUG-003】上传 .txt 非图片文件竟然可以提交成功"
