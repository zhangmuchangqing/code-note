#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/15  17:10
@Author : 2185428966@qq.com
@File   : app_service.py
"""

from dataclasses import dataclass


from pkg.sqlalchemy import SQLAlchemy

from internal.model import App
from injector import inject
import uuid


@inject
@dataclass
class AppService:
    """应用服务逻辑"""
    db: SQLAlchemy
    # 创建应用
    def create_app(self) -> App:
        # 开启上下文管理器
        with self.db.auto_commit():
            # 创建模型的实体类
            app = App(name="测试机器人",account_id=uuid.uuid4(),icon="",description="这是一个简单的聊天机器人")
            # 将实体类添加到session会话中
            self.db.session.add(app)

        return app
    # 获取应用信息
    def get_app(self,id:uuid.UUID) -> App:

        app = self.db.session.query(App).get(id)
        return app
    # 修改应用信息
    def update_app(self,id:uuid.UUID)->App:
        # 开启上下文管理器
        with self.db.auto_commit():
            app = self.get_app(id)
            app.name = "zz"
        return app
    # 删除应用
    def delete_app(self,id : uuid.UUID)->App:
        # 开启上下文管理器
        with self.db.auto_commit():
            app = self.get_app(id)
            self.db.session.delete(app)
        return app