#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/16  15:05
@Author : 2185428966@qq.com
@File   : sqlalchemy.py
"""
import importlib.util
import os
import sys
from contextlib import contextmanager

# 在导入 flask_sqlalchemy 之前，直接从文件路径强制加载真实的 sqlalchemy 到 sys.modules
# 这样 flask_sqlalchemy 内部 import sqlalchemy 时直接从缓存中获取，避免解析到本项目的 pkg/sqlalchemy
for _sp in sys.path:
    _sa_init = os.path.join(_sp, 'sqlalchemy', '__init__.py')
    if 'pkg' not in _sa_init and os.path.isfile(_sa_init):
        _spec = importlib.util.spec_from_file_location('sqlalchemy', _sa_init)
        _sa_module = importlib.util.module_from_spec(_spec)
        sys.modules['sqlalchemy'] = _sa_module
        _spec.loader.exec_module(_sa_module)
        break

from flask_sqlalchemy import SQLAlchemy as _SQLAlchemy

class SQLAlchemy(_SQLAlchemy):
    """重写flask_sqlalchemy中的核心类，实现自动提交"""
    @contextmanager
    def auto_commit(self):
        try:
            yield
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e