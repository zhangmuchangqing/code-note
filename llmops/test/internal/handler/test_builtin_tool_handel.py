#！user/bin/env python
#-*- coding :utf-8  -*-
"""
@Time   :2026/10/24  13:56
@Author : 2185428966@qq.com
@File   : test_builtin_tool_handel.py
"""
import pytest
from pkg.response import HttpCode


class TestBuiltinToolHandel:
    """内置工具处理器测试类"""
    def test_get_categories(self,client):
        """测试获取所有分类信息"""
        resp = client.get("/api/builtin-tools/categories")
        assert resp.status_code == 200
        assert resp.json.get("code") == HttpCode.SUCCESS
        assert len(resp.json.get("data")) > 0

    def test_get_builtin_tools(self,client):
        resp = client.get("/api/builtin-tools")
        assert resp.status_code == 200
        assert resp.json.get("code") == HttpCode.SUCCESS
        assert len(resp.json.get("data")) > 0
        """测试获取所有内置工具信息"""

    @pytest.mark.parametrize("provider_name,tool_name",[
        ("google","google_serper"),
        ("imooc","imooc_llmops"),
    ])
    def test_get_provider_tool(self,provider_name,tool_name,client):
        """测试获取指定信息接口"""
        resp = client.get(f"/api/builtin-tools/{provider_name}/tools/{tool_name}")
        assert resp.status_code == 200
        if provider_name == "google":
            assert resp.json.get("code") == HttpCode.SUCCESS
            assert resp.json.get("data").get("name") == tool_name
        elif provider_name == "imooc":
            assert resp.json.get("code") == HttpCode.NOT_FOUND

    @pytest.mark.parametrize("provider_name",[
        "google","imooc",
    ])
    def test_get_provider_icon(self,provider_name,client):
        """测试工具提供商名字获取icon接口"""
        resp = client.get(f"/api/builtin-tools/{provider_name}/icon")
        assert resp.status_code == 200
        if provider_name == "imooc":
            assert resp.json.get("code") == HttpCode.NOT_FOUND

