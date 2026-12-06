#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/10  14:20
@Author : 2185428966@qq.com
@File   : app_handler.py
"""
import uuid
import os
from uuid import UUID
from dataclasses import dataclass

from injector import inject

from internal.schema.app_scheam import CompletionReq
from pkg.response import success_json, validate_error_json, success_message
from internal.exception import FailException
from internal.service import AppService
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser




@inject
@dataclass
class AppHandler:
    """应用控制器"""
    app_service: AppService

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

    def debug(self,app_id:UUID):
        """聊天接口"""
        # 1.提取从接口中获取的输入
        req=CompletionReq()
        if not req.validate():
            return validate_error_json(req.errors)


        # 构建组件
        prompt = ChatPromptTemplate.from_messages([
        ( "{query}")
        ])

        # 2.构建AI客户端，并发起请求（通过 ChatOpenAI 调用智谱 API）
        llm = ChatOpenAI(
            model="glm-4-flash",
            # base_url=os.getenv("OPENAI_BASE_URL", "https://open.bigmodel.cn/api/paas/v4/"),
            # api_key=os.getenv("OPENAI_API_KEY"),
        )

        # 3.构建链并调用，得到AI响应
        chain = prompt | llm | StrOutputParser()

        content = chain.invoke({"query": req.query.data})

        return success_message(content)


    def ping(self):
        raise FailException("数据未找到")