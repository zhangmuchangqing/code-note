#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/18  15:13
@Author : 2185428966@qq.com
@File   : 手写Chain实现简易版本.py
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


# 定义一个链
class Chain:
    steps: list

    def __init__(self, steps: list):
        self.steps = steps

    def invoke(self,input:Any)->Any:
        for step in self.steps:
            input = step.invoke(input)
            print(f"步骤：{step}")
            print(f"输出：{input}")
            print("="*50)
        return input

# 编排链
chain = Chain([prompt,llm,parser])
# 执行链并获取结果
print(chain.invoke({"query":"你好"}))