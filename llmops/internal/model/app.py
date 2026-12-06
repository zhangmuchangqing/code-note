#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/15  12:31
@Author : 2185428966@qq.com
@File   : app.py
"""


from sqlalchemy import Column, PrimaryKeyConstraint, Index, text
from sqlalchemy.types import String, Text, DateTime, UUID


from internal.extension.database_extension import db


class App(db.Model):
    """AI应用基础模型类"""
    __tablename__ = "app"
    __table_args__ = (
        PrimaryKeyConstraint("id", name="pk_app_id"),
        Index("idx_app_account_id", "account_id"),
    )

    id = Column(UUID, nullable=False, server_default=text("uuid_generate_v4()"))
    account_id = Column(UUID)
    name = Column(String(255),  nullable=False,server_default=text("''::character varying"))
    icon = Column(String(255),  nullable=False,server_default=text("''::character varying"))
    description = Column(Text,  nullable=False,server_default=text("''::text"))
    status = Column(String(255),  nullable=False,server_default=text("''::character varying"))
    create_time = Column(
        DateTime,
        nullable=False,
        server_default=text("CURRENT_TIMESTAMP(0)"),
        server_onupdate=text("CURRENT_TIMESTAMP(0)"))
    update_time = Column(DateTime, nullable=False,server_default=text("CURRENT_TIMESTAMP(0)"))