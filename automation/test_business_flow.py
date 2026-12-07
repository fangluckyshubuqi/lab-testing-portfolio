# -*- coding: utf-8 -*-
"""借还业务场景测试

设计思路：用最少的用例覆盖最多的接口——按用户真实操作顺序串起来。
    本项目的业务链：
        新增设备 -> 查询确认入库 -> 借阅 -> 查借阅记录 -> 归还 -> 回查状态 -> 清理
    一条用例串起 8 个接口，任一环节返回异常整条即失败，因此它同时充当冒烟用例。

清理策略：
    归还动作在库里会写两张表——borrow（借阅）与 retur（归还），
    所以只删设备是不够的，三张表都要删。用 try/finally 包住，
    保证中途断言失败时也会执行清理，不给数据库留脏数据。
"""
import time

import allure

from api_client import assert_code
from config import CODE_SUCCESS


def _cleanup(api, book_no):
    """按标准码删除本次用例产生的借阅记录、归还记录与设备。"""
    resp = api.get("/borrow/page", params={"bookNo": book_no, "pageNum": 1, "pageSize": 20})
    for row in assert_code(resp, CODE_SUCCESS)["data"]["list"]:
        if row.get("bookNo") == book_no:
            api.delete("/borrow/delete/" + str(row["id"]))

    resp = api.get("/borrow/pageRetur", params={"pageNum": 1, "pageSize": 200})
    for row in assert_code(resp, CODE_SUCCESS)["data"]["list"]:
        if row.get("bookNo") == book_no:
            api.delete("/borrow/deleteRetur/" + str(row["id"]))

    resp = api.get("/book/page", params={"bookNo": book_no, "pageNum": 1, "pageSize": 20})
    for row in assert_code(resp, CODE_SUCCESS)["data"]["list"]:
        if row.get("bookNo") == book_no:
            api.delete("/book/delete/" + str(row["id"]))


@allure.feature("借还业务场景")
class TestBorrowFlow:

    @allure.title("新增设备→借阅→归还→清理 完整业务链")
    def test_add_borrow_return_delete(self, api):
        # 用时间戳保证标准码、用户名不重复，用例可以反复跑
        suffix = str(int(time.time() * 1000))[-6:]
        book_no = "FLOW-" + suffix
        user_name = "流程用户" + suffix[-4:]
        today = time.strftime("%Y-%m-%d")

        try:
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

            # ---------- 2. 查询设备，确认入库 ----------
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

            # ---------- 4. 查借阅记录，拿到记录 id ----------
            resp = api.get("/borrow/page", params={"bookNo": book_no, "pageNum": 1, "pageSize": 10})
            borrows = assert_code(resp, CODE_SUCCESS)["data"]["list"]
            assert len(borrows) >= 1, f"借阅后查不到 {book_no} 的借阅记录"
            borrow = borrows[0]
            assert borrow["userName"] == user_name

            # ---------- 5. 归还 ----------
            # id 必须带上：后端 saveRetur 用 updateStatus(状态, id) 更新借阅记录，
            # 传 null 时 SQL 影响 0 行，但接口照样返回 code=200（静默失败）
            resp = api.post("/borrow/saveRetur", json={
                "id": borrow["id"],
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

            # ---------- 6. 回查状态，确认真的变成已归还 ----------
            # 只断言 code=200 抓不到"状态没更新"这类问题，必须回查数据
            resp = api.get("/borrow/page", params={"bookNo": book_no, "pageNum": 1, "pageSize": 10})
            returned = assert_code(resp, CODE_SUCCESS)["data"]["list"][0]
            assert returned["status"] == "已归还", f"归还后借阅状态仍为 {returned['status']}"
        finally:
            # ---------- 7. 清理：借阅、归还、设备三张表都不留痕迹 ----------
            _cleanup(api, book_no)
