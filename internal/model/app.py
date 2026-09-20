#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/15  12:31
@Author : 2185428966@qq.com
@File   : app.py
"""
import uuid
from datetime import datetime
from sqlalchemy import (
    Column,
    Text,
    String,
    UUID,
    DateTime,
    PrimaryKeyConstraint,
    Index,


)

from internal.extension.database_extension import db


class App(db.Model):
    """AI应用基础模型类"""
    __tablename__ = "app"
    __table_args__ = (
        PrimaryKeyConstraint("id",name="pk_app_id"),
        Index("idx_app_account_id", "account_id"),
    )

    id = Column(UUID, default=uuid.uuid4, nullable=False)
    account_id = Column(UUID, nullable=False)
    name = Column(String(255), default="", nullable=False)
    icon = Column(String(255), default="", nullable=False)
    description = Column(Text, default="", nullable=False)
    status = Column(String(255), default="", nullable=False)
    create_time = Column(DateTime, nullable=False, default=datetime.now())
    update_time = Column(DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)