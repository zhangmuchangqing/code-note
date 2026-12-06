#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/11  20:58
@Author : 2185428966@qq.com
@File   : app_scheam.py
"""

from flask_wtf import FlaskForm
from wtforms import StringField
from wtforms.validators import DataRequired, Length


class CompletionReq(FlaskForm):
    """基础聊天接口请求验证器"""
    # 验证规则：必填，长度最大为2000
    query = StringField("query", validators=[
        DataRequired(message="用户的提问是必填的"),
    Length(max=2000,message="用户的提问数据最大长度为2000"),
    ])