#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
自动排查并修复 PostgreSQL uuid-ossp 扩展问题
使用 SQLAlchemy 连接，无需单独安装 psycopg2
"""
import os
import sys
from urllib.parse import urlparse

# 加载环境变量
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(project_root, ".env")

# 手动解析 .env 文件
def load_env(filepath):
    if not os.path.exists(filepath):
        return
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))

load_env(env_path)

DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI", "")


def parse_db_uri(uri):
    """解析 PostgreSQL URI"""
    if uri.startswith("postgresql+"):
        uri = uri.replace("postgresql+psycopg2://", "postgresql://")
    result = urlparse(uri)
    return {
        "host": result.hostname or "localhost",
        "port": result.port or 5432,
        "database": result.path.lstrip("/").split("?")[0] if result.path else "postgres",
        "user": result.username or "postgres",
        "password": result.password or "",
    }


def check_and_fix_uuid_ossp():
    """检查并修复 uuid-ossp 扩展"""
    if not DATABASE_URI:
        print("❌ 错误: 未找到 SQLALCHEMY_DATABASE_URI 配置")
        print(f"   请检查 {env_path} 文件")
        return False

    db_info = parse_db_uri(DATABASE_URI)
    print(f"🔍 正在连接数据库: {db_info['host']}:{db_info['port']}/{db_info['database']}")
    print(f"   用户: {db_info['user']}")

    conn = None
    try:
        # 使用 pg8000 或 psycopg2，优先尝试 pg8000（纯 Python）
        try:
            import pg8000.native
            conn = pg8000.native.Connection(
                host=db_info["host"],
                port=db_info["port"],
                database=db_info["database"],
                user=db_info["user"],
                password=db_info["password"],
            )
            cursor = conn
            db_api = "pg8000"
        except ImportError:
            try:
                import psycopg2
                conn = psycopg2.connect(
                    host=db_info["host"],
                    port=db_info["port"],
                    database=db_info["database"],
                    user=db_info["user"],
                    password=db_info["password"],
                )
                conn.autocommit = True
                cursor = conn.cursor()
                db_api = "psycopg2"
            except ImportError:
                print("❌ 错误: 未找到数据库驱动")
                print("   请安装以下任一驱动:")
                print("   pip install pg8000    (纯 Python，推荐)")
                print("   pip install psycopg2  (需要 C 编译器)")
                print("   pip install psycopg2-binary")
                return False

        # 1. 检查当前数据库
        cursor.run("SELECT current_database(), current_user, version()") if db_api == "pg8000" else cursor.execute("SELECT current_database(), current_user, version()")
        db_name, user, version = cursor.fetchone()
        print(f"\n✅ 连接成功 (驱动: {db_api})")
        print(f"   当前数据库: {db_name}")
        print(f"   当前用户: {user}")
        print(f"   PostgreSQL 版本: {version.split()[0]}")

        # 2. 检查 uuid-ossp 扩展是否已安装（系统级别）
        sql = """
            SELECT name, installed_version, default_version
            FROM pg_available_extensions
            WHERE name = 'uuid-ossp'
        """
        cursor.run(sql) if db_api == "pg8000" else cursor.execute(sql)
        available = cursor.fetchone()
        if not available:
            print("\n❌ 错误: 系统未安装 uuid-ossp 扩展包")
            print("   请使用以下命令安装（需要管理员权限）:")
            print("   Windows: 在 PostgreSQL 安装目录运行")
            print("   Linux: sudo apt-get install postgresql-contrib")
            print("   macOS: brew install postgresql")
            return False

        print(f"\n📦 uuid-ossp 扩展包已安装")
        print(f"   已安装版本: {available[1] or '未启用'}")
        print(f"   默认版本: {available[2]}")

        # 3. 检查当前数据库是否已启用扩展
        sql = """
            SELECT extname, extversion, extnamespace::regnamespace
            FROM pg_extension
            WHERE extname = 'uuid-ossp'
        """
        cursor.run(sql) if db_api == "pg8000" else cursor.execute(sql)
        enabled = cursor.fetchone()

        if enabled:
            print(f"\n✅ uuid-ossp 扩展已在当前数据库启用")
            print(f"   版本: {enabled[1]}")
            print(f"   Schema: {enabled[2]}")
        else:
            print(f"\n⚠️ uuid-ossp 扩展未在当前数据库启用")
            print(f"   正在尝试启用...")
            try:
                sql = 'CREATE EXTENSION IF NOT EXISTS "uuid-ossp" SCHEMA public'
                cursor.run(sql) if db_api == "pg8000" else cursor.execute(sql)
                print("   ✅ 扩展启用成功!")
            except Exception as e:
                print(f"   ❌ 启用失败: {e}")
                print(f"   请检查当前用户是否有 CREATE 权限")
                return False

        # 4. 检查 search_path
        sql = "SHOW search_path"
        cursor.run(sql) if db_api == "pg8000" else cursor.execute(sql)
        search_path = cursor.fetchone()[0]
        print(f"\n🔍 当前 search_path: {search_path}")

        if "public" not in search_path.split(","):
            print("   ⚠️ public schema 不在搜索路径中")
            print("   建议执行: SET search_path TO public, \"$user\"")

        # 5. 测试 uuid_generate_v4() 函数
        print(f"\n🧪 测试 uuid_generate_v4() 函数...")
        try:
            sql = "SELECT uuid_generate_v4()"
            cursor.run(sql) if db_api == "pg8000" else cursor.execute(sql)
            uuid_val = cursor.fetchone()[0]
            print(f"   ✅ 测试成功! 生成的 UUID: {uuid_val}")
        except Exception as e:
            print(f"   ❌ 测试失败: {e}")
            # 尝试用 schema 前缀
            try:
                sql = "SELECT public.uuid_generate_v4()"
                cursor.run(sql) if db_api == "pg8000" else cursor.execute(sql)
                uuid_val = cursor.fetchone()[0]
                print(f"   ✅ 使用 public.uuid_generate_v4() 成功: {uuid_val}")
                print(f"   💡 提示: 你的 search_path 可能不包含 public schema")
            except Exception as e2:
                print(f"   ❌ public.uuid_generate_v4() 也失败: {e2}")
                return False

        # 6. 检查所有相关函数
        print(f"\n📋 uuid-ossp 提供的函数列表:")
        sql = """
            SELECT p.proname, n.nspname as schema
            FROM pg_proc p
            JOIN pg_namespace n ON p.pronamespace = n.oid
            WHERE p.proname LIKE 'uuid_%'
            ORDER BY p.proname
        """
        cursor.run(sql) if db_api == "pg8000" else cursor.execute(sql)
        functions = cursor.fetchall()
        for func_name, schema in functions:
            print(f"   - {schema}.{func_name}")

        if db_api == "psycopg2":
            cursor.close()
        print(f"\n🎉 排查完成，uuid-ossp 扩展工作正常!")
        return True

    except Exception as e:
        error_str = str(e).lower()
        if "connection" in error_str or "refused" in error_str or "timeout" in error_str:
            print(f"\n❌ 数据库连接失败: {e}")
            print(f"   请检查:")
            print(f"   1. PostgreSQL 服务是否启动")
            print(f"   2. 连接信息是否正确 (host, port, user, password)")
            print(f"   3. 数据库 '{db_info['database']}' 是否存在")
        else:
            print(f"\n❌ 发生错误: {e}")
        return False
    finally:
        if conn:
            try:
                conn.close()
            except:
                pass


if __name__ == "__main__":
    print("=" * 60)
    print("PostgreSQL uuid-ossp 扩展自动排查工具")
    print("=" * 60)
    success = check_and_fix_uuid_ossp()
    sys.exit(0 if success else 1)