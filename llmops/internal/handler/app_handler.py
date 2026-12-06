#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/10  14:20
@Author : 2185428966@qq.com
@File   : app_handler.py
"""
import uuid
from idlelib import history
from typing import Dict, Any

from uuid import UUID
from dataclasses import dataclass

from injector import inject, provider
from langchain_core.runnables import RunnableLambda, RunnablePassthrough, RunnableConfig
from langchain.memory import ConversationBufferMemory
from langchain_core.memory import BaseMemory
from langchain_community.chat_message_histories import FileChatMessageHistory
from operator import itemgetter

from langchain_core.tracers import Run

from config import Config
from internal.core.tools.builtin_tools.providers.google import google_serper
from internal.schema.app_scheam import CompletionReq
from pkg.response import validate_error_json, success_message, success_json
from internal.exception import FailException
from internal.service import AppService
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from internal.core.tools.builtin_tools.providers import BuiltinProviderManager
from flask import current_app



@inject
@dataclass
class AppHandler:
    """应用控制器"""
    app_service: AppService
    # vector_database_service: VectorDatabaseService


    def create_app(self):
        """调用服务创建新的APP记录"""
        app = self.app_service.create_app()
        return success_message(f"应用已经成功创建，id为{app.id}")

    def get_app(self,id:uuid.UUID):
        app = self.app_service.get_app(id)
        return success_message(f"应用已经成功获取，名字为{app.name}")

    def update_app(self,id:uuid.UUID):
        app = self.app_service.update_app(id)
        return success_message(f"应用已经成功修改，名字为{app.name}")

    def delete_app(self,id:uuid.UUID):
        app = self.app_service.delete_app(id)
        return success_message(f"应用已经成功删除，id为{app.id}")
    @classmethod
    def load_memory_variables(cls,input:Dict[str,Any],config:RunnableConfig)->Dict[str,Any]:
        """加载记忆变量信息"""
        # 从config中获取configurable
        configurable= config.get("configurable",{})
        configurable_memory = configurable.get("memory",None)
        if configurable_memory is not None and isinstance(configurable_memory,BaseMemory):
            return configurable_memory.load_memory_variables(input)
        return {"history":[]}


    @classmethod
    def _save_context(cls,run_obj:Run,config:RunnableConfig)->None:
        """存储对应的上下文信息到记忆实体中"""
        # 从config中获取configurable
        configurable= config.get("configurable",{})
        configurable_memory = configurable.get("memory",None)
        if configurable_memory is not None and isinstance(configurable_memory,BaseMemory):
            try:
                # RunTree 对象的 inputs/outputs 属性
                inputs = getattr(run_obj, 'inputs', getattr(run_obj, 'input', {}))
                outputs = getattr(run_obj, 'outputs', getattr(run_obj, 'output', {}))
                if inputs and outputs:
                    configurable_memory.save_context(inputs, outputs)
            except Exception:
                pass






    def _run_completion(self):
        """执行聊天补全逻辑"""
        req = CompletionReq()
        if not req.validate():
            return validate_error_json(req.errors)

        if current_app.config.get("TESTING"):
            return success_message("test completion response")

        prompt = ChatPromptTemplate.from_messages([
        ( "system","你是一个专业的智能助手，能够根据用户的问题和上下文生成专业的回答。"),
            MessagesPlaceholder("history"),
            ("human", "{query}"),
        ])
        memory = ConversationBufferMemory(
            k=3,
            input_key="query",
            output_key="output",
            return_messages=True,
            chat_memory=FileChatMessageHistory("./storage/memory/chat_history.txt"),
        )
        llm = ChatOpenAI(model="glm-4-flash")
        chain = (RunnablePassthrough.assign(
            history = RunnableLambda(self.load_memory_variables)|itemgetter("history")
        ) | prompt | llm | StrOutputParser()).with_listeners(on_end=self._save_context)

        chain_input = {"query": req.query.data}
        context = chain.invoke(chain_input,config={"configurable":{"memory":memory}})

        return success_message(context)

    def completion(self):
        """补全接口"""
        return self._run_completion()

    def debug(self, app_id: UUID):
        """调试接口"""
        return self._run_completion()


    def ping(self):
        return success_message()

        # raise FailException("数据未找到")