#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/10  15:03
@Author : 2185428966@qq.com
@File   : http.py
"""
import os

from flask_migrate import Migrate
from flask_cors import CORS
from config import Config
from flask import Flask
from pkg.sqlalchemy import SQLAlchemy
from internal.router import Router
from internal.exception import CustomException
from pkg.response import json,Response,HttpCode


class Http(Flask):
    """Http服务引擎"""


    def __init__(self,
                 *args,
                 conf:Config,
                 db:SQLAlchemy,
                 migrate:Migrate,
                 router:Router,
                 **kwargs,
                 ):
        # 调用父类构造函数初始化
        super().__init__(*args,**kwargs)

        # 初始化应用配置
        self.config.from_object(conf)
        
       #注册绑定异常错误处理
        self.register_error_handler(Exception,self._register_error_handler)
        # 初始化flask扩展
        db.init_app(self)
        migrate.init_app(self,db,directory="internal\\migration")
        # 解决前后端跨域问题
        CORS(self, origins=["http://localhost:5173"], supports_credentials=True)

        # 注册应用路由
        router.register_router(self)

    def _register_error_handler(self,error:Exception) :
# 1.异常信息是不是我们自定义的异常如果是可以提取message和code等信息
        if isinstance(error,CustomException) :
            return json(Response(
                code=error.code,
                message=error.message,
                data=error.data if  error.data is not None else {},            ))
# 2.如果我们的自定义异常，则可能是程序，数据库抛出的异常，也可以提取信息，设置为FAIL状态码

        if self.debug or os.getenv("FLASK_ENV")=="development":
            raise error

        else:
            return json(Response(
                code= HttpCode.FAIL,
                message = str(error),
                data={},
        ))