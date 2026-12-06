#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/9  17:57
@Author : 2185428966@qq.com
@File   : test.py
"""
from injector import Injector,inject


class A:
    name:str = "llmops"

@inject
class B:
    def __init__(self,a:A):
        self.a = a
    def print(self) :
        print(self.a.name)