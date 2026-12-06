#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/10  14:28
@Author : 2185428966@qq.com
@File   : router.py
"""
from dataclasses import dataclass

from flask import Flask,Blueprint

from injector import inject
from internal.handler import AppHandler,BuiltinToolHandler


@inject
@dataclass
class Router:
    """路由"""
    app_handler: AppHandler
    builtin_tool_handler: BuiltinToolHandler

    def register_router(self,app:Flask):
        """注册路由"""
        # 1.创建路由
        bp = Blueprint("llmops",__name__,url_prefix="/api")
        # 将url与对应的控制器做绑定
        bp.add_url_rule("/ping",view_func=self.app_handler.ping)
        bp.add_url_rule("/apps/<uuid:app_id>/debug",methods=["POST"],view_func=self.app_handler.debug)
        bp.add_url_rule("/app/completion",methods=["POST"],view_func=self.app_handler.completion)
        bp.add_url_rule("/app",methods=["POST"],view_func=self.app_handler.create_app)
        bp.add_url_rule("/app/<uuid:id>",methods=["GET"],view_func=self.app_handler.get_app)
        bp.add_url_rule("app/<uuid:id>",methods=["POST"],view_func=self.app_handler.update_app)
        bp.add_url_rule("app/<uuid:id>/delete",methods={"POST"},view_func=self.app_handler.delete_app)
        # 内置插件观察模块
        bp.add_url_rule("/builtin-tools",view_func=self.builtin_tool_handler.get_builtin_tool_handler)
        bp.add_url_rule("/builtin-tools/<string:provider_name>/tools/<string:tool_name>",view_func=self.builtin_tool_handler.get_provider_tool)


        bp.add_url_rule("/builtin-tools/<string:provider_name>/icon",view_func=self.builtin_tool_handler.get_provider_icon)
        bp.add_url_rule("/builtin-tools/categories",view_func=self.builtin_tool_handler.get_categories)

        # 在应用上注册蓝图
        app.register_blueprint(bp)