# -*- coding: utf-8 -*-
"""一键生成 Allure HTML 报告。

前置：需已安装 allure 命令行（npm i -g allure-commandline 或下载解压并配置 PATH）。
用法：先 pytest 生成 allure-results，再运行本脚本生成 allure-report。
"""
import os

# 生成报告：把原始结果 allure-results 渲染成 HTML 到 allure-report
cmd = "allure generate ./allure-results -o ./allure-report --clean"
print("执行命令：", cmd)
os.system(cmd)

# 生成后可执行：allure open ./allure-report   在浏览器查看
