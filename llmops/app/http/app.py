#！user/bin/venv python
#-*- coding :utf-8  -*-
"""
@Time   :2026/9/10  15:14
@Author : 2185428966@qq.com
@File   : app.py
"""
import os
from pathlib import Path

import dotenv
from injector import Injector
from internal.router import Router
from internal.server.http import Http
from flask_migrate import Migrate

from config import Config
from pkg.sqlalchemy import SQLAlchemy
from .module import ExtensionModule

#将env加载到环境变量中
_env_path = Path(__file__).parent.parent.parent / '.env'
dotenv.load_dotenv(_env_path)

conf = Config()

injector = Injector(modules=[ExtensionModule])
app = Http(__name__,
           conf=conf,
           db=injector.get(SQLAlchemy),
           router = injector.get(Router),
           migrate = injector.get(Migrate),
           )

if __name__ == "__main__":
 app.run(debug=True)