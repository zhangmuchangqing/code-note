#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/15  19:36
@Author : 2185428966@qq.com
@File   : provider_entity.py
"""
import os

import yaml
from pydantic import BaseModel,Field
from typing import Any
from .tools_entity import ToolsEntity
from internal.lib.helper import dynamic_import


class ProviderEntity(BaseModel):
    """服务提供商实体，映射的数据是provider.yaml里的每条记录"""
    name: str   #名字
    label:str   #标签
    description:str #描述
    icon:str    #图标地址
    background:str #图标的颜色
    category:str #分类信息
    created_at:int = 0 #创建时间



class Provider(BaseModel):
    """服务提供商,在该类下，可以获取到该服务提供商的所有工具，描述，图标等多个信息"""
    name: str   #服务提供商的名字
    position: int #服务提供商的顺序
    tools_entity_map: dict[str,ToolsEntity] = Field(default_factory=dict)#工具实体映射表
    provider_entity: ProviderEntity #服务提供商实体
    tools_func_map: dict[str,Any] = Field(default_factory=dict)#工具函数映射表

    def __init__(self,**kwargs):
       """构造函数完成对应服务提供商的初始化"""
       super().__init__(**kwargs)
       self._provider_init()




    class Config:
        protect_names = ()

    def get_tool(self, tool_name: str) -> Any:
        """根据工具名字获取到该服务商下的指定工具"""
        return self.tools_func_map.get(tool_name)
    def get_tool_entity(self,tool_name: str) -> ToolsEntity:
        """根据工具名字获取到该服务商下的指定工具实体/信息列表"""
        return self.tools_entity_map.get(tool_name)
    def get_tools_entities(self) -> list[ToolsEntity]:
        """获取该服务商下的所有工具实体/信息列表"""
        return list(self.tools_entity_map.values())

    def _provider_init(self,**kwargs):
      """服务提供商初始化函数"""
      # 获取当前类所在的文件路径，计算得到对应服务提供商的路径/地址
      current_path = os.path.abspath(__file__)
      entitles_path = os.path.dirname(current_path)
      builtin_tools_path = os.path.dirname(entitles_path)
      provider_path = os.path.join(builtin_tools_path,"providers",self.name)
      # 组装获取positions.yaml的数据
      positions_yaml_path = os.path.join(provider_path,"positions.yaml")
      with open(positions_yaml_path,encoding="utf-8") as f:
          positions_yaml_data = yaml.safe_load(f)
      # 循环遍历读取位置信息获取服务提供商的工具的名字
      for tool_name in positions_yaml_data:
              # 获取工具的yaml数据（支持文件名和tool_name不完全一致的情况）
              tools_entity_path = os.path.join(provider_path,f"{tool_name}.yaml")
              if not os.path.exists(tools_entity_path):
                  # 尝试查找providers目录下所有yaml文件，匹配name字段
                  for filename in os.listdir(provider_path):
                      if filename.endswith('.yaml') and filename != 'positions.yaml':
                          candidate_path = os.path.join(provider_path, filename)
                          with open(candidate_path, encoding="utf-8") as f:
                              candidate_data = yaml.safe_load(f)
                          if isinstance(candidate_data, dict) and candidate_data.get('name') == tool_name:
                              tools_entity_path = candidate_path
                              break
                          elif isinstance(candidate_data, list):
                              for item in candidate_data:
                                  if isinstance(item, dict) and item.get('name') == tool_name:
                                      tools_entity_path = candidate_path
                                      break
                              else:
                                  continue
                              break
              with open(tools_entity_path,encoding="utf-8") as f:
                  tool_yaml_data = yaml.safe_load(f)

              # 将工具信息实体赋值填充到tools_entity_map中
              self.tools_entity_map[tool_name] = ToolsEntity(**tool_yaml_data)

              # 动态导入对应的工具并填充到tools_func_map中
              self.tools_func_map[tool_name] = dynamic_import(
                  f"internal.core.tools.builtin_tools.providers.{self.name}",
                  tool_name,
              )