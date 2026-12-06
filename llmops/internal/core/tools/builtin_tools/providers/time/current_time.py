#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/18  14:17
@Author : 2185428966@qq.com
@File   : current_time.py
"""
from datetime import datetime
from typing import Any

from langchain_core.tools import BaseTool


class CurrentTimeTool(BaseTool):
    """一个用于获取当前时间的工具"""
    name: str = "current_time"
    description: str = "一个用于获取当前时间的工具。"


    def _run(self, *args: Any, **kwargs: Any) -> Any:
        """获取当前系统的时间并进行格式化后返回"""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S %Z")
def current_time() -> BaseTool:
    """返回获取当前时间的langchain工具"""
    return CurrentTimeTool()
















