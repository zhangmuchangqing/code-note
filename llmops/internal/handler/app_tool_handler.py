#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/26  17:12
@Author : 2185428966@qq.com
@File   : app_tool_handler.py
"""

from injector import inject
from dataclasses import dataclass

@inject
@dataclass
class AppToolHandler:
    """自定义API插件处理器"""


    def validate_openapi_achema(self):
        """验证OpenAPI schema字符串是否正确"""

