# -*- coding: utf-8 -*-
"""pytest 全局夹具：浏览器驱动、已登录状态。

关键设计：
- driver：Selenium 4.6+ 内置 Selenium Manager，会自动下载匹配当前 Chrome 的驱动，无需手动配 chromedriver。
- logged_in_driver：用【接口登录】拿到用户信息和菜单，写入浏览器 localStorage，
  直接进入系统 —— 从而绕过登录页的前端图形验证码。这是企业 UI 自动化的标准做法。
"""
import json
import os

import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from config import WEB_URL, API_URL, ADMIN_USERNAME, ADMIN_PASSWORD, CHROMEDRIVER_PATH


@pytest.fixture(scope="session")
def driver():
    """创建浏览器（会话级，全部用例共用），结束后关闭

    默认有头运行（能看到操作过程）；
    设置环境变量 HEADLESS=1 则无头运行（适合 CI / 不想弹窗口时）。
    """
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--window-size=1920,1080")
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")

    service = Service(executable_path=CHROMEDRIVER_PATH)  # 指定本地匹配驱动
    drv = webdriver.Chrome(service=service, options=options)
    drv.implicitly_wait(3)
    yield drv
    drv.quit()


@pytest.fixture(scope="session")
def logged_in_driver(driver):
    """接口登录 -> 注入 localStorage -> 进入首页（跳过验证码）"""
    resp = requests.post(
        f"{API_URL}/user/login",
        json={"username": ADMIN_USERNAME, "password": ADMIN_PASSWORD},
        timeout=10,
    )
    body = resp.json()
    assert body.get("code") == "200", f"接口登录失败，返回：{body}"

    user_info = body["data"]
    menus = user_info.get("menus", [])

    # 先打开一次站点，让 localStorage 有归属域
    driver.get(WEB_URL + "/login")
    driver.execute_script(
        "window.localStorage.setItem('user', arguments[0]);", json.dumps(user_info, ensure_ascii=False)
    )
    driver.execute_script(
        "window.localStorage.setItem('menus', arguments[0]);", json.dumps(menus, ensure_ascii=False)
    )
    # 进入首页
    driver.get(WEB_URL + "/home")
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """用例失败时自动截图到 img/，作为缺陷证据"""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")
        if drv:
            try:
                import os
                import time as _t
                from config import PATH
                img_dir = os.path.join(PATH, "img")
                os.makedirs(img_dir, exist_ok=True)
                file_name = f"fail_{item.name}_{_t.strftime('%Y%m%d%H%M%S')}.png"
                drv.save_screenshot(os.path.join(img_dir, file_name))
            except Exception:
                pass
