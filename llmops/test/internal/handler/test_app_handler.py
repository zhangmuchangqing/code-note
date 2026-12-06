#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/13  19:03
@Author : 2185428966@qq.com
@File   : test_app_handler.py
"""

from pkg.response import HttpCode
import pytest


class TestAppHandler:
    """app控制器的测试类"""
    @pytest.mark.parametrize("query",[None,"你好","你是谁"])
    def test_completion(self,query,client):
        resp = client.post("/api/app/completion",json={"query":query})
        assert resp.status_code == 200
        if query is None:
            assert resp.json.get("code") == HttpCode.VALIDATE_ERROR
        else:
            assert resp.json.get("code") == HttpCode.SUCCESS