# -*- coding: utf-8 -*-
"""登录接口参数化测试

对应课程第 4 天"读取外部数据文件（参数化）"：
    用例数据写在 data/login_cases.json 里，代码只写一遍，跑多组数据。
    想加用例只要改 json，不用改代码。
"""
import json
import os

import allure
import pytest

from api_client import ApiClient, assert_code

# 读取同目录下的 data/login_cases.json
DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "login_cases.json")
with open(DATA_PATH, encoding="utf-8") as f:
    CASES = json.load(f)


@allure.feature("登录接口（参数化）")
class TestLoginParam:

    @allure.title("登录：{case}")
    @pytest.mark.parametrize(
        "case,username,password,expected_code",
        [(c["case"], c["username"], c["password"], c["expected_code"]) for c in CASES],
    )
    def test_login_cases(self, case, username, password, expected_code):
        """一条用例跑 json 里所有数据"""
        resp = ApiClient().post("/user/login", json={
            "username": username,
            "password": password,
        })
        data = assert_code(resp, expected_code)

        # 登录成功时再校验一下有没有返回 token
        if expected_code == "200":
            assert data["data"].get("token"), "登录成功但响应里没有 token"
