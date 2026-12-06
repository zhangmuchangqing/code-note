from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os

from typing import TypedDict,Annotated
from langgraph.graph import StateGraph ,START,END
from langgraph.graph.message import add_messages

# 指定 .env 文件的绝对路径（在项目根目录）
project_root = r"D:\cs\code\llmops\llmos-api"
dotenv_path = os.path.join(project_root, ".env")
load_dotenv(dotenv_path, override=True)

llm = ChatOpenAI(
    model="glm-4-flash",
    api_key=os.getenv("ZHIPU_API_KEY"),
    base_url=os.getenv("ZHIPU_BASE_URL")
)


# 创建状态图，并使用GraphState作为状态数据
class GraphState(TypedDict):
    """图结构的状态数据"""
    messages: Annotated[list, add_messages]
    user_name: str

def chatbot(state:GraphState) -> GraphState:
    """聊天机器人节点,使用大语言模型根据传递的消息列表生成内容"""
    ai_message = llm.invoke(state["messages"])
    return {"messages":  [ai_message]}

graph_builder =StateGraph(GraphState)

# 添加节点

graph_builder.add_node("llm",chatbot)

# 添加边
graph_builder.add_edge(START,"llm")
graph_builder.add_edge("llm",END)


# 编译图为Runnable可运行
graph = graph_builder.compile()


# 调用图架构应用
print(graph.invoke({"messages": ["human:","你好,你是谁?"],"user_name":"zz"}))
