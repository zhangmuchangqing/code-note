#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/18  15:33
@Author : 2185428966@qq.com
@File   : LCEL表达式简化版本.py
"""
from typing import Any

import dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langsmith.evaluation import llm_evaluator

dotenv.load_dotenv()


# 构建组件
prompt = ChatPromptTemplate.from_template("{query}")
llm = ChatOpenAI(model="glm-4-flash")
parser = StrOutputParser()
# 创建链
chain   = prompt | llm | parser
# 调用链
print(chain.invoke({"query":"你好"}))