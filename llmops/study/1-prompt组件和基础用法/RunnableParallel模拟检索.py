#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/18  16:28
@Author : 2185428966@qq.com
@File   : RunnableParallel模拟检索.py
"""
import dotenv
from operator import itemgetter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableParallel


dotenv.load_dotenv()

def retrieval(query:str)->str:
    """一个模拟的检索函数"""
    print("正在检索：",query)
    return "我是zz"


# 编排prompt
prompt = ChatPromptTemplate.from_template("""请根据用户问题回答,可以参考对应的上下文进行生成，
<context>
{context}
</context>

用户的提问是：{query}""")



# 构建大语言模型
llm = ChatOpenAI(model="glm-4-flash")

# 构建输出解析器
parser = StrOutputParser()

# 构建链
chain =RunnableParallel({
    "context": lambda x:retrieval(x["query"]),
    "query": itemgetter("query"),
}) | prompt | llm | parser
# 调用链
res = chain.invoke({"query": "你好，我是谁"})
print(res)