#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/18  16:04
@Author : 2185428966@qq.com
@File   : runnableparalllel使用技巧.py
"""
import dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableParallel

dotenv.load_dotenv()

# 编排prompt
joke_prompt = ChatPromptTemplate.from_template("请将一个关于{subject}的笑话，短一些")
poem_prompt = ChatPromptTemplate.from_template("请写一篇关于{subject}的诗,短一些")

# 创建大语言模型
llm = ChatOpenAI(model="glm-4-flash")

# 创建输出解析器
parser = StrOutputParser()

#编排对应的链
joke_chain = joke_prompt | llm | parser
poem_chain = poem_prompt | llm | parser

# 创建并行链
map_chain = RunnableParallel({
    "joke":joke_chain,
    "poem":poem_chain,
})

res = map_chain.invoke({"subject":"程序员"})

print(res)