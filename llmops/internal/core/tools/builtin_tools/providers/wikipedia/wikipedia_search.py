#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/19  15:34
@Author : 2185428966@qq.com
@File   : wikipedia_search.py
"""
from langchain_community.tools.wikipedia.tool import WikipediaQueryInput
from langchain_core.tools import BaseTool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from internal.lib.helper import add_attribute

@add_attribute("args_schema",WikipediaQueryInput)
def wikipedia_search(**kwargs) -> BaseTool:
    """返回维基百科搜索工具"""
    return WikipediaQueryRun(
        api_wrapper=WikipediaAPIWrapper()
    )