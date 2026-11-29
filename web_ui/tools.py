# -*- coding: utf-8 -*-
"""工具模块：日志与数据驱动。

GetLog(name) 返回按天切分、同时输出到控制台与 log/web.log 的 logger；
read_json(path) 读取 json 数据文件，供 testcases 做数据驱动。
"""
import json
import logging
import os
from logging import handlers

from config import PATH


class GetLog:
    """日志器（单例，按天切分，保留 3 天）"""
    __log = None

    @classmethod
    def get_log(cls):
        if cls.__log is None:
            cls.__log = logging.getLogger("web_ui")
            cls.__log.setLevel(logging.INFO)
            log_dir = os.path.join(PATH, "log")
            os.makedirs(log_dir, exist_ok=True)
            tf = handlers.TimedRotatingFileHandler(
                filename=os.path.join(log_dir, "web.log"),
                when="midnight", interval=1, backupCount=3, encoding="utf-8",
            )
            fmt = "%(asctime)s %(levelname)s [%(filename)s(%(funcName)s:%(lineno)d)] - %(message)s"
            tf.setFormatter(logging.Formatter(fmt))
            cls.__log.addHandler(tf)
        return cls.__log


def read_json(file_name, keys=None):
    """读取 data 目录下的 json。
    keys 为空返回原始列表；传入 keys 时返回 [(v1,v2,...), ...] 供 parametrize 使用。
    """
    file_path = os.path.join(PATH, "data", file_name)
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if keys:
        return [tuple(item[k] for k in keys) for item in data]
    return data


log = GetLog.get_log()
