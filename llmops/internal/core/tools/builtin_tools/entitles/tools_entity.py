#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/15  19:48
@Author : 2185428966@qq.com
@File   : tools_entity.py.py
"""
from token import NUMBER
from typing import Optional, Any
from pydantic import BaseModel,Field
from enum import Enum

class ToolParamType(str, Enum):
    """工具参数类型"""
    STRING = "string"
    NUMBER = "number"
    BOOLEAN = "boolean"
    SELECT = "select"




class TOOLParam(BaseModel):
    """工具参数类型"""
    name: str   #参数的实际名字
    label:str   #参数的展示标签
    type:str   #参数的类型
    required:bool = False #是否必填参数
    default:Optional[Any] = None #默认值
    min:Optional[float] = None #最小值
    max:Optional[float] = None #最大值
    options:list[dict[str,Any]] = Field(default_factory=list)#下拉菜单选项列表



class ToolsEntity(BaseModel):
    """工具实体，映射的数据是工具名.yaml里的每条记录"""
    name: str   #工具名字
    label:str   #工具标签
    description:str #工具描述
    params:list[TOOLParam] = Field(default_factory=list)#工具参数列表


class CategoryEntity(BaseModel):
    """分类实体，映射的数据是categories.yaml里的每条记录"""
    category: str  # 分类标识
    name: str      # 分类名称
    icon: str      # 图标文件名