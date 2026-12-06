#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/27  15:21
@Author : 2185428966@qq.com
@File   : openapi-schema.py
"""

from pydantic import BaseModel, Field
from sqlalchemy.engine import default


class OpenISchema(BaseModel):
    """openapi 规范的数据结构"""
    description: str = Field(default="",description="工具提供者的描述信息")
    server: str = Field(default="",description="工具提供者的服务器地址")
    paths: dict[str, dict] = Field(default={},description="工具提供者的路径信息")

