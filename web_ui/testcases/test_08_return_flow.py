# -*- coding: utf-8 -*-
"""还设备端到端 + 库存一致性验证（业务闭环）。

包含两类用例：
1. test_return_flow_end_to_end：借阅 -> 还设备 -> 还设备列表可查到（正向闭环，应通过）
2. test_stock_deduct_after_borrow：借阅后库存应 -1（当前系统不扣库存，标记为已知缺陷 BUG-005，xfail）
"""
import time

import allure
import pytest

from pages.borrow_add_page import BorrowAddPage
from pages.borrow_list_page import BorrowListPage
from pages.equip_list_page import EquipListPage
from pages.retur_list_page import ReturListPage

# 借阅用的固定设备（库存充足）
DEVICE_CODE = "TS30-001"


@allure.feature("还设备端到端")
class TestReturnFlow:

    @allure.story("还设备闭环")
    @allure.title("借阅→借阅列表还设备→还设备列表可查到记录")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.critical
    def test_return_flow_end_to_end(self, logged_in_driver):
        """完整闭环：借阅 -> 列表点还设备 -> 还设备列表按用户查到"""
        user_name = "归还验证" + str(int(time.time()))[-4:]

        # ① 借阅添加
        add = BorrowAddPage(logged_in_driver)
        add.open_page()
        assert add.select_device_by_code(DEVICE_CODE), f"未选中设备 {DEVICE_CODE}"
        add.fill_user(user_name, "13700000001")
        add.click_submit()
        time.sleep(1)
        assert add.has_notify(), "借阅提交后未出现成功提示"

        # ② 借阅列表：搜索该用户并点【还设备】
        lst = BorrowListPage(logged_in_driver)
        lst.open_page()
        lst.search_by_user(user_name)
        assert lst.get_row_count() >= 1, f"借阅列表未查询到用户 {user_name} 的记录"
        assert lst.has_return_button(), "已借出记录未显示【还设备】按钮"
        lst.click_return_first()
        assert lst.has_notify(), "点击还设备后未出现成功提示"

        # ③ 还设备列表：验证归还记录已生成
        ret = ReturListPage(logged_in_driver)
        ret.open_page()
        ret.search_by_user(user_name)
        assert ret.get_row_count() >= 1, f"还设备列表未查询到用户 {user_name} 的归还记录"

    @allure.story("库存一致性")
    @allure.title("BUG-005：借阅后可用数量应减1，实际不变")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.xfail(
        reason="已知缺陷 BUG-005：借阅不扣减库存，同一设备可被无限超借（后端 save 只插 borrow 表，未更新 book.score）",
        strict=True,
    )
    def test_stock_deduct_after_borrow(self, logged_in_driver):
        """借阅 1 台后，设备可用数量应减 1；当前系统不扣减"""
        equip = EquipListPage(logged_in_driver)
        equip.open_equip_list()
        before = equip.get_available_count(DEVICE_CODE)
        assert before is not None, f"未读取到 {DEVICE_CODE} 的可用数量"

        # 借阅 1 台
        add = BorrowAddPage(logged_in_driver)
        add.open_page()
        assert add.select_device_by_code(DEVICE_CODE), f"未选中设备 {DEVICE_CODE}"
        add.fill_user("库存验证" + str(int(time.time()))[-4:], "13600000001")
        add.click_submit()
        time.sleep(1)
        assert add.has_notify(), "借阅提交失败"

        # 再读库存
        equip2 = EquipListPage(logged_in_driver)
        equip2.open_equip_list()
        after = equip2.get_available_count(DEVICE_CODE)
        assert after == before - 1, (
            f"【BUG-005】借阅后可用数量未扣减：借阅前={before}，借阅后={after}，"
            f"预期={before - 1}。同一设备可被无限超借"
        )
