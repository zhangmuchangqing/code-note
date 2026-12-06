#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/29  10:21
@Author : 2185428966@qq.com
@File   : 摘要缓冲混合记忆.py
"""
import os
import dotenv

from openai import OpenAI
from typing_extensions import Any

dotenv.load_dotenv(r"D:\cs\code\llmops\llmos-api\.env")

# max_tokens用于判断是否需要生成新的摘要
# summary用于存储当前对话的摘要
# chat_history用于存储当前对话的历史记录
# get_num_tokens用于计算传入文本的token数
# save_content用于存储新的交流对话
# get_buffer_string用于将历史记录转换为字符串
# load_memory_variables用于加载记忆变量信息
# summary_text用于将旧的摘要和传入的对话生成新的摘要

class ConversationSummaryBufferMemory:
      """摘要缓冲混合记忆类"""
      def __init__(self,summary: str = '',chat_histories: list = None,max_tokens: int = 300):
            self.summary = summary
            self.chat_histories = [] if chat_histories is None else chat_histories
            self.max_tokens = max_tokens
            self._client =OpenAI(base_url=os.getenv("OPENAI_BASE_URL"),api_key=os.getenv("OPENAI_API_KEY"))

      @classmethod
      def get_num_tokens(cls,query: str)->int:
            """计算传入文本的token数"""
            return len(query)

      def save_content(self,human_query: str,ai_content: str)->None:
            """存储新一次对话"""
            self.chat_histories.append({"human": human_query, "AI": ai_content})

            buffer_string = self.get_buffer_string()

            tokens = self.get_num_tokens(buffer_string)

            if tokens > self.max_tokens:
                  first_chat = self.chat_histories[0]
                  print("新摘要生成中")
                  self.summary = self.summary_text(
                        self.summary,
                        f"human {first_chat.get('human')}\nAI {first_chat.get('AI')}")
                  print("新摘要生成成功", self.summary)
                  del   self.chat_histories[0]




      def get_buffer_string(self)->str:
            """将历史记录转换为字符串"""
            buffer: str = ""
            for chat in self.chat_histories:
                        buffer += f"human {chat.get('human')}\nAI {chat.get('AI')}\n\n"
            return buffer.strip()


      def load_memory_variables(self)->dict[str,Any]:
            """加载记忆变量为一个字典，便于格式化到prompt中"""
            buffer_string = self.get_buffer_string()
            return {
                  "chat_history": f"摘要：{self.summary}\n\n历史信息：{buffer_string}\n"}

      def summary_text(self,origin_summary: str,new_line: str)->str:
            """用于将旧摘要和传入的新对话生成一个新摘要"""
            prompt = f"""
            你是一个专业的智能助手，能够根据用户的问题和上下文生成专业的回答。
            当前摘要：{origin_summary}
            新对话：{new_line}
            新摘要：
            """
            completion = self._client.chat.completions.create(
                  model="glm-4", # type: ignore
                  messages=[
                        {"role": "user", "content": prompt},
                  ],
            )
            return completion.choices[0].message.content









# 创建客户端
client = OpenAI(base_url=os.getenv("OPENAI_BASE_URL"),
                api_key=os.getenv("OPENAI_API_KEY"))

memory = ConversationSummaryBufferMemory("",[],300)

# 创建一个死循环用于人机对话
while True:
      # 获取人类的输入
      query = input("human：")

      # 判断下输入是否为q，如果是则退出
      if query == "q":
            break
      #向智谱AI的接口发起请求，获取AI的回复

      memory_variables = memory.load_memory_variables()
      answer_prompt = (
            "你是一个强大的智能助手，能够根据用户的问题和上下文生成专业的回答。\n\n"
            f"{memory_variables.get('chat_history')}\n\n"
            f"用户的提问是：{query}\n\n"
      )
      response = client.chat.completions.create(
            model="glm-4", # type: ignore
            messages=[
                  {"role": "user", "content": answer_prompt},
            ],
            stream=True,
      )


#       循环读取流式响应的文内容
      print("AI：", flush=True, end="")
      ai_content = ""
      for chunk in response:
            content = chunk.choices[0].delta.content
            if content is None:
                  break
            ai_content += content
            print(content, flush=True, end="")
      print("")
      memory.save_content(query,ai_content)
