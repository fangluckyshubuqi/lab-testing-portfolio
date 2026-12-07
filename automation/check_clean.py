# -*- coding: utf-8 -*-
"""跑用例前后对比数据库里的测试数据残留情况。

用法：
    python check_clean.py before
    python check_clean.py after

只做只读查询，不写库。
"""
import json
import sys
import urllib.request

BASE = "http://localhost:9090"


def call(path, method="GET", body=None, token=None):
    headers = {"Content-Type": "application/json;charset=utf-8"}
    if token:
        headers["token"] = token
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, headers=headers, method=method)
    return json.loads(urllib.request.urlopen(req, timeout=10).read().decode())


def total(path, key, token):
    """取分页接口的 total 字段，key 是 list 或 records"""
    resp = call(path, token=token)
    return resp["data"]["total"]


def count_flow_borrows(token):
    """数借阅记录里有多少条业务链用例留下的 FLOW- 记录"""
    resp = call("/borrow/page?pageNum=1&pageSize=500", token=token)
    rows = resp["data"]["list"]
    return len([r for r in rows if str(r.get("bookNo", "")).startswith("FLOW-")])


def count_flow_books(token):
    resp = call("/book/page?pageNum=1&pageSize=500", token=token)
    rows = resp["data"]["list"]
    return len([r for r in rows if str(r.get("bookNo", "")).startswith("FLOW-")])


def count_qa_users(token):
    resp = call("/user/page?pageNum=1&pageSize=500", token=token)
    rows = resp["data"]["records"]
    return len([r for r in rows if str(r.get("username", "")).startswith("qa_")])


def main():
    tag = sys.argv[1] if len(sys.argv) > 1 else "check"
    token = call("/user/login", "POST", {"username": "admin", "password": "admin"})["data"]["token"]

    book = total("/book/page?pageNum=1&pageSize=1", "list", token)
    user = total("/user/page?pageNum=1&pageSize=1", "records", token)
    borrow = total("/borrow/page?pageNum=1&pageSize=1", "list", token)
    retur = total("/borrow/pageRetur?pageNum=1&pageSize=1", "list", token)

    print(f"===== {tag} =====")
    print(f"设备总数   : {book}")
    print(f"用户总数   : {user}")
    print(f"借阅总数   : {borrow}")
    print(f"归还总数   : {retur}")
    print(f"残留 FLOW- 设备 : {count_flow_books(token)}")
    print(f"残留 FLOW- 借阅 : {count_flow_borrows(token)}")
    print(f"残留 qa_ 用户   : {count_qa_users(token)}")


if __name__ == "__main__":
    main()
