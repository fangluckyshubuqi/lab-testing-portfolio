# -*- coding: utf-8 -*-
"""BasePage：所有页面类的父类，封装元素定位、输入、点击、等待、截图等公共操作。"""
import os
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import PATH, TIMEOUT
from tools import log


class BasePage:
    def __init__(self, driver, timeout=TIMEOUT):
        self.driver = driver
        self.timeout = timeout

    # ---------- 基础操作 ----------
    def open(self, url):
        """打开网址"""
        log.info(f"打开页面：{url}")
        self.driver.get(url)

    def find(self, loc):
        """显式等待 + 定位单个可见元素（找不到会抛超时异常）"""
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(loc)
        )

    def find_all(self, loc):
        """定位一组元素"""
        WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(loc)
        )
        return self.driver.find_elements(*loc)

    def input(self, loc, text):
        """清空并输入"""
        log.info(f"输入 {loc} -> {text}")
        ele = self.find(loc)
        ele.clear()
        ele.send_keys(text)

    def click(self, loc):
        """点击"""
        log.info(f"点击 {loc}")
        self.find(loc).click()

    def get_text(self, loc):
        """获取文本"""
        return self.find(loc).text

    def is_exist(self, loc):
        """判断元素是否存在（存在返回 True，超时返回 False）"""
        try:
            WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(loc)
            )
            return True
        except Exception:
            return False

    # ---------- 辅助 ----------
    def is_visible(self, loc, timeout=5):
        """判断元素是否可见（display:none 的元素返回 False）"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(loc)
            )
            return True
        except Exception:
            return False

    def wait_url_contains(self, text):
        """等待 URL 包含指定字符串"""
        WebDriverWait(self.driver, self.timeout).until(EC.url_contains(text))

    def screenshot(self, file_name):
        """截图保存到 img 目录（失败时留证据）"""
        img_dir = os.path.join(PATH, "img")
        os.makedirs(img_dir, exist_ok=True)
        self.driver.save_screenshot(os.path.join(img_dir, file_name))

    def sleep(self, seconds=1):
        time.sleep(seconds)
