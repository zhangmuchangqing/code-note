#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/15  16:04
@Author : 2185428966@qq.com
@File   : google_serper.py
"""
from langchain_community.tools import GoogleSerperRun
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field
from internal.lib.helper import add_attribute


class GoogleSerperArgsSchema(BaseModel):
    """谷歌SerperAPI搜索参数描述"""
    query: str = Field(description="要搜索的查询语句")


@add_attribute("args_schema",GoogleSerperArgsSchema)
def google_serper(**kwargs) -> BaseTool:
    """谷歌搜索工具，用于搜索互联网"""
    return GoogleSerperRun(
        name="Google Search",
        description="这是一个低成本的谷歌搜索API，当你需要搜索时事的时候，可以使用该工具，该工具的输入是一个查询语句",
        args_schema=GoogleSerperArgsSchema,
        api_wrapper=GoogleSerperAPIWrapper(),


    )