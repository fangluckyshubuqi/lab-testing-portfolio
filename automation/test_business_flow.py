# -*- coding: utf-8 -*-
"""借还业务场景测试

设计思路：用最少的用例覆盖最多的接口——按用户真实操作顺序串起来。
    本项目的业务链：
        新增设备 -> 查询确认入库 -> 借阅 -> 查借阅记录 -> 归还 -> 删除设备（清理）
    一条用例串起 6 个接口，任一环节返回异常整条即失败，因此它同时充当冒烟用例。
"""
import time

import allure

from api_client import assert_code
from config import CODE_SUCCESS


@allure.feature("借还业务场景")
class TestBorrowFlow:

    @allure.title("新增设备→借阅→归还→删除 完整业务链")
    def test_add_borrow_return_delete(self, api):
        # 用时间戳保证标准码、用户名不重复，用例可以反复跑
        suffix = str(int(time.time() * 1000))[-6:]
        book_no = "FLOW-" + suffix
        user_name = "流程用户" + suffix[-4:]
        today = time.strftime("%Y-%m-%d")

        # ---------- 1. 新增设备 ----------
        resp = api.post("/book/save", json={
            "name": "流程设备" + suffix[-4:],
            "bookNo": book_no,
            "nums": 5,
            "score": 5,
            "category": "全站仪",
            "description": "业务链测试用",
        })
        assert_code(resp, CODE_SUCCESS)

        # ---------- 2. 查询设备，确认入库并拿到 id ----------
        # 注意：/book/page 用 PageHelper 分页，数据在 data.list（/equip/page 在 data.records）
        resp = api.get("/book/page", params={"bookNo": book_no, "pageNum": 1, "pageSize": 10})
        records = assert_code(resp, CODE_SUCCESS)["data"]["list"]
        assert len(records) >= 1, f"新增后查不到设备 {book_no}"
        device = records[0]
        assert device["bookNo"] == book_no
        assert device["nums"] == 5

        # ---------- 3. 借阅该设备 ----------
        resp = api.post("/borrow/save", json={
            "bookName": device["name"],
            "bookNo": book_no,
            "userName": user_name,
            "userPhone": "13800000002",
            "score": 1,
            "days": 7,
        })
        assert_code(resp, CODE_SUCCESS)

        # ---------- 4. 查借阅记录，确认已借出 ----------
        resp = api.get("/borrow/page", params={"bookNo": book_no, "pageNum": 1, "pageSize": 10})
        borrows = assert_code(resp, CODE_SUCCESS)["data"]["list"]
        assert len(borrows) >= 1, f"借阅后查不到 {book_no} 的借阅记录"
        borrow = borrows[0]
        assert borrow["userName"] == user_name

        # ---------- 5. 归还 ----------
        resp = api.post("/borrow/saveRetur", json={
            "bookName": borrow["bookName"],
            "bookNo": borrow["bookNo"],
            "userName": borrow["userName"],
            "userPhone": borrow["userPhone"],
            "score": borrow["score"],
            "days": borrow["days"],
            "returnDate": borrow.get("returnDate") or today,
            "realDate": today,
            "status": "已归还",
        })
        assert_code(resp, CODE_SUCCESS)

        # ---------- 6. 清理：删除测试设备 ----------
        resp = api.delete("/book/delete/" + str(device["id"]))
        assert_code(resp, CODE_SUCCESS)
