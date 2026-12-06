#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/18  15:01
@Author : 2185428966@qq.com
@File   : duckduckg_search.py
"""
from langchain_core.tools import BaseTool
from langchain_community.tools import DuckDuckGoSearchRun
from pydantic import BaseModel, Field
from internal.lib.helper import add_attribute



class DDGTnput(BaseModel):
    query: str = Field(description="要搜索的查询")

@add_attribute("args_schema",DDGTnput)
def duckduckgo_search()->BaseTool:
    """返回DuckDuckGo搜索工具"""
    return DuckDuckGoSearchRun(
        description="一个注重隐私的搜索引擎",
        args_schema=DDGTnput,
    )