#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/20  14:12
@Author : 2185428966@qq.com
@File   : builtin_tool_service.py
"""
import mimetypes
import os
from typing import Any

from injector import inject
from  dataclasses import dataclass
from internal.core.tools.builtin_tools.categories import BuiltinCategoryManager

from internal.core.tools.builtin_tools.providers import BuiltinProviderManager
from flask import current_app
from langchain_core.tools import BaseTool
from internal.exception import NotFoundException

@inject
@dataclass
class BuiltinToolService:
    """内置工具服务"""
    builtin_provider_manager: BuiltinProviderManager
    builtin_category_manager: BuiltinCategoryManager
    def get_builtin_tools(self)->list:
        """获取LLMos项目中内置提供商+工具对应的信息"""
        # 获取所有的提供商
        providers = self.builtin_provider_manager.provider_map.values()
        builtin_tools = []
        # 遍历所有的提供商并提取工具信息
        for provider in providers:
            provider_entity = provider.provider_entity
            builtin_tool = {
                **provider_entity.model_dump(exclude=["icon"]),
                "tools": [],
            }
            # 循环遍历当前提供商下的所有工具实体
            for tool_entity in provider.get_tools_entities():
                # 从提供者中获取对应的工具函数
                tool = provider.get_tool(tool_entity.name)
                # 构建工具实体信息
                tool_dict = {
                    **tool_entity.model_dump(),
                    "inputs": self.get_tool_inputs(tool),
                }
                builtin_tool["tools"].append(tool_dict)
            builtin_tools.append(builtin_tool)
        return builtin_tools
    #   除了工具实体，还需要提取工具的inputs代表大语言模型的输入参数信息

    #     组装提取所有信息为list，并返回

    def get_provider_tool(self,provider_name:str,tool_name:str)->dict:
        """根据传递的提供者名字+工具名字获取对应的工具信息"""
       # 获取内置的提供商
        provider = self.builtin_provider_manager.get_provider(provider_name)
        if provider is None:
            raise NotFoundException(f"该提供商{provider_name}不存在")

#       获取该提供商下对应的工具
        tool_entity = provider.get_tool_entity(tool_name)
        if tool_entity is None:
            raise NotFoundException(f"该工具{tool_name}不存在")
#       组装提供商和工具实体信息
        provider_entity = provider.provider_entity
        tool = provider.get_tool(tool_name)


        builtin_tool = {
            "provider":{**provider_entity.model_dump(exclude=["icon","created_at"])},
                       **tool_entity.model_dump(),
                       "created_at": provider_entity.created_at,
                       "inputs": self.get_tool_inputs(tool),}

        return builtin_tool




    def get_provider_icon(self,provider_name:str)->tuple[bytes,str]:
        """根据传递的提供者名字获取对应的icon图标流信息"""
    #     获取对应的工具提供者
        provider = self.builtin_provider_manager.get_provider(provider_name)
        if not provider:
            raise NotFoundException(f"该工具提供者{provider_name}不存在")

    # 获取项目的根路径信息
        root_path = os.path.dirname(os.path.dirname(current_app.root_path))

    # 拼接得到提供者所在的文件夹
        provider_path = os.path.join(
            root_path, "internal", "core", "tools", "builtin_tools", "providers", provider_name,)

    # 拼接得到icon对应的路径
        icon_path = os.path.join(provider_path, "_asset", provider.provider_entity.icon)

    #     检测icon是否存在
        if not os.path.exists(icon_path):
            raise NotFoundException(f"该工具提供者_asset下未提供图标")
    #     读取icon的类型
        mimetype, _ = mimetypes.guess_type(icon_path)
        mimetype = mimetype or  "application/octet-stream"
    #     读取icon的字节数据
        with open(icon_path, "rb") as f:
            byte_data = f.read()
            return byte_data, mimetype

    def get_categories(self) -> dict[str,Any]:
        """获取所有的内置分类信息，涵盖了category，name，icon"""
        category_map = self.builtin_category_manager.get_category_map()
        return [{
            "name": category["entity"].name,
            "category": category["entity"].category,
            "icon": category["icon"],
        } for category in category_map.values()]




    def get_tool_inputs(self):
        """获取所有的内置分类信息，涵盖了categary，name，icon"""
        pass

    @classmethod
    def get_tool_inputs(cls,tool)->list:
        """根据传入的工具获取inputs信息"""
        inputs = []
        if isinstance(tool, BaseTool) and tool.args_schema is not None:

            for field_name, model_field in tool.args_schema.model_fields.items():
                inputs.append({
                    "name": field_name,
                    "description": model_field.description or "",
                    "required": model_field.is_required(),
                    "type": getattr(model_field.annotation, "__name__", str(model_field.annotation)),
                })
        return inputs