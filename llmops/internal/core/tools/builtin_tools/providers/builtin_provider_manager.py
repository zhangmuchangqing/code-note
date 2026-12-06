#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/15  16:25
@Author : 2185428966@qq.com
@File   : builtin_provider_manager.py
"""
import yaml
import os
from typing import Any

from injector import inject,singleton
from pydantic import BaseModel,Field

from internal.core.tools.builtin_tools.entitles import ProviderEntity,Provider


@inject
@singleton
class BuiltinProviderManager(BaseModel):
    """服务提供商工厂类"""
    provider_map: dict[str,Provider] = Field(default_factory=dict)

    def __init__(self,**kwargs):
        """构造函数，初始化对应的provider_tool_map"""
        super().__init__(**kwargs)
        self._init_provider_tool_map()
    def get_provider(self,provider_name:str) -> Provider:
        """根据传递名字获取服务提供商"""
        return self.provider_map.get(provider_name)
    def get_providers(self) ->list[Provider]:
        """获取所有服务提供商列表"""
        return list(self.provider_map.values())
    def get_provider_entity(self,provider_name:str=None) -> list[ProviderEntity]:
        """获取所有服务提供商实体列表信息"""
        return [provider.provider_entity for provider in self.provider_map.values()]
    def get_tool(self,provider_name:str,tool_name:str) -> Any:
        """根据服务提供商的名字+工具的名字，来获取特定的工具实体"""
        provider = self.get_provider(provider_name)

        if provider is None:
           return None
        return provider.get_tool(tool_name)


    def _init_provider_tool_map(self) -> None:
        """项目初始化的时候获取服务提供商，工具的映射关系并填充 provider_tool_map"""

        # 检测provider_tool_map是否为空
        if self.provider_map:
           return
        # 获取当前文件/类所在的文件路径
        current_path = os.path.abspath(__file__)
        providers_path = os.path.dirname(current_path)
        providers_yaml_path = os.path.join(providers_path,"provider.yaml")
        # 读取provider.yaml的数据
        with open(providers_yaml_path,encoding="utf-8") as f:
            providers_yaml_data = yaml.safe_load(f)

        # 循环遍历provider.yaml的数据
        for idx, provider_data in enumerate(providers_yaml_data):
                provider_entity = ProviderEntity(**provider_data)
                self.provider_map[provider_entity.name] = Provider(
                    name=provider_entity.name,
                    position=idx+1,
                    provider_entity=provider_entity,
                )