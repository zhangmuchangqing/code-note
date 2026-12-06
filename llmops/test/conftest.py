#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/13  19:19
@Author : 2185428966@qq.com
@File   : conftest.py
"""

import pytest
from app.http.app import app

@pytest.fixture
def client():
    """获取Flask应用的测试应用，并返回"""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
