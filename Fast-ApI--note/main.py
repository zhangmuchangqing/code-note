from sqlalchemy import select

from fastapi import Depends, FastAPI, HTTPException, Path, Query

import uvicorn

# 创建fastapi实例
app = FastAPI()


@app.get("/")
async def read_root():
    return {"message": "Hello World123"}


# @app.get("/hello/{name}")
# async def read_item(name: str):
#     return {"message": f"Hello {name}"}

# @app.get("/user/hello")
# async def fastapi_hello():
#     return{"msg":"我正在学习fastAPI"}

# 类型注解
# 路由参数
# @app.get("/book/{id}")
# async def read_book(id: int = Path(...,gt=0,lt=101,description="图书ID，取值范围1-100")):
#         return {"message": f"这是第 {id}本图书"}

# @app.get("/BOOK_NAME/{name}")
# async def book_name(name:str = Path(...,min_length=2,max_length=10,description="图书名称，取值范围2-10个字符")):
#     return {"msg": f"这是本图书的名称：{name}"}


# 查询参数
# 需求  查询新闻  分页  skip   跳过的记录数 limit  返回的记录数 10
# @app.get("/news/news_list")
# async def get_news_list(skip:int=Query(0,description="跳过的记录数",lt=100),
#                         limit:int=Query(10,description="返回的记录数")):
#     return {"skip":skip,"limit":limit}

# # 注册 用户名和密码   str
# from pydantic import BaseModel,Field
# class User(BaseModel):
#     username:str = Field(default="zz",min_length=2,max_length=10,description="用户名")
#     password:str = Field(...,min_length=6,max_length=12,description="密码")


# @app.post("/register")
# async def register(user:User):
#     return {"message": f"注册成功，用户名：{user.username}，密码：{user.password}"}
    

# 响应
# 需求响应html 代码
# from fastapi.responses import HTMLResponse
# @app.get("/html",response_class=HTMLResponse)
# async def get_html():
#     return "<h1>Hello</h1>"

# # 需求 返回文件内容
# from fastapi.responses import FileResponse
# @app.get("/data")
# async def get_data():
#     # 文件目录
#     path="data/1.jpg"
#     return FileResponse(path)



# # 需求 自定义响应的数据格式
# from pydantic import BaseModel
# class News(BaseModel):
#     id:int
#     username:str
#     password:str
# @app.get("/news/{id}",response_model=News)
# async def get_news(id:int):
#     return {
#         "id":id,
#         "username":f"用户名{id}",
#         "password":"123456"

    # }


# 异常处理
# # 按 id查询新闻 id 1~6
# from fastapi import HTTPException
# @app.get("/news/{id}")
# async def get_news(id:int):
#     id_list=[1,2,3,4,5,6]
#     if id not in id_list:
#         raise HTTPException(status_code=404,detail="新闻不存在")
#     return{"id":id}

# 中间件   控制所有请求的通用代码
# @app.middleware("http")
# async def middleware1(request,call_next):
#     print("中间件1  开始")
#     response=await call_next(request)   # 异步函数   异步执行的代码 
#     print("中间件1  结束")
#     return response 


# @app.middleware("http")
# async def middleware2(request,call_next):
#     print("中间件2  开始")
#     response=await call_next(request)   # 异步函数   异步执行的代码 
#     print("中间件2 结束")
#     return response 

# 依赖注入  在指定的地方看需求
# 分页参数逻辑共用  新闻列表和用户列表


# 定义依赖项
# async def common_params(
#         skip:int=Query(0,description="跳过的记录数",ge=0),
#         limit:int=Query(10,description="返回的记录数",le=60)
# ):
#     return {"skip":skip,"limit":limit}
# # 导入depends
# from fastapi import Depends
# # 声明依赖项   注入依赖项

# @app.get("/news/news_list")
# async def get_news_list(common = Depends(common_params)):

#     return common

# @app.get("/user/user_list")
# async def get_user_list(common = Depends(common_params)):
#     return common





#   创建数据库表

# 1、创建异步引擎
# 1.1 导入create_async_engine函数
from sqlalchemy.ext.asyncio import create_async_engine  # 创建异步引擎
# AsyncSession 会话类  async_sessionmaker 工程类 
from sqlalchemy.ext.asyncio import AsyncSession,async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped  # 声明式基类、映射列、类型映射
from datetime import datetime
from sqlalchemy import DateTime, Float, String, func
from pydantic import BaseModel
ASYNC_DATABASE_URL="mysql+aiomysql://root:123456@localhost:3306/fastapi?charset=utf8mb4"
# # 异步引擎
async_engine=create_async_engine(
       ASYNC_DATABASE_URL,
       echo=True, # 可选  输出  sql  日志
       pool_size=10, #设置连接池活跃的连接数量
       max_overflow=20,# 允许额外的连接数
)

# # 2.定义模型类

# # 2.1基类（创建时间和更新时间）          继承DeclarativeBASE  （包含通用属性和字段的映射）
class Base (DeclarativeBase):
    creat_time :Mapped[datetime]=mapped_column(DateTime,insert_default=func.now(),default=func.now(),comment="创建时间")
    update_time :Mapped[datetime]=mapped_column(DateTime,insert_default=func.now(),default=func.now(),onupdate=func.now(),comment="更新时间")


# # 2,2 定义数据库表对应的模型类  (书籍表  id 书名  作者 价格 出版社)
class Book(Base):
    __tablename__="book"
    id :Mapped[int]=mapped_column(primary_key=True,comment="书籍id")
    bookname:Mapped[str]= mapped_column(String(255),comment="书名")
    author: Mapped[str]= mapped_column(String(255),comment="作者")
    price :Mapped[float]=mapped_column(Float,comment="价格")
    publisher :Mapped[str]=mapped_column(String(255),comment="出版社")

# # 3建表   定义函数建表      fastAPI启动的时候调用建表的函数
# async def cerate_tables():
# #    获取数据库的异步引擎  创建事务  建表
#     async with async_engine.begin() as conn:
#         # 使用base  模型类的元数据来创建
#         await conn.run_sync(Base.metadata.create_all)

# # 启动时调用函数
# @app.on_event("startup")
# async def on_startup():
#     await cerate_tables()



# 路由匹配中使用ORM   
# 查询功能的接口  查询图书 依赖注入:创建依赖项获取数据库会话+depends  注入路由处理函数

# 异步会话工厂（预设好的会话类）
AsyncSessionLocal =async_sessionmaker(
bind = async_engine,#  绑定数据库引擎 
class_ = AsyncSession,#  指定会话类
expire_on_commit=False, # 不自动过期会话 不会重新查询数据库
)
# 依赖项：FastAPI 路由通过 Depends(get_database) 注入数据库会话
async def get_database():
    # 创建异步上下文管理器，自动管理会话的开启与关闭
    async with AsyncSessionLocal() as session:
        try:
            # 将数据库会话交给路由处理函数使用
            yield session
            # 路由函数正常执行完毕后，提交事务（写入数据库）
            await session.commit()
        except Exception:
            # 发生异常时回滚事务，撤销未提交的变更
            await session.rollback()
            # 重新抛出异常，让 FastAPI 的异常处理器统一处理
            raise
        finally:
            # 无论成功还是失败，最终都会关闭会话，归还连接到连接池
            await session.close()

# # ORM创建表-路由处理函数
# @app.get("/book")
# async def get_book(db: AsyncSession = Depends(get_database)):
# # 查询功能
#    result= await db.execute(select(Book))
#    book=result.scalars().all()
#    return book
    
 
#操作数据   查询操作-获取数据
# @app.get("/book")
# async def get_book(db: AsyncSession = Depends(get_database)):
# # 查询功能
#     result= await db.execute(select(Book))
#     # 获取所有数据
#     # book=result.scalars().all()
#     # 获取第一条数据
#     book=result.scalar().first()
#     # 获取指定主键值的记录
#     book=result.get(Book,1)
#     return book



#操作数据   查询操作--条件应用
# 使用路径参数查询图书id
# @app.get("/book/get_id/{id}")
# async def get_book(id:int,db: AsyncSession = Depends(get_database)):
# # 查询功能
#     result= await db.execute(select(Book).where(Book.id==id))
   
#     # 有可能返回有可能没有
#     book=result.scalar_one_or_none()
#     return book




# # 分页查询
# @app.get("/book/page")
# # page_size 每页记录数  page 当前页
# async def get_book_page(
#     page:int,
#     page_size:int,
#     db: AsyncSession = Depends(get_database)):
#     result= await db.execute(select(Book).offset((page-1)*page_size).limit(page_size))
#     book=result.scalars().all()
#     return book



# 数据库新增
# 用户输入图书信息  新增图书


# 请求体参数
# class Bookbase(BaseModel):
#     id:int
#     bookname:str
#     author:str
#     price:float
#     publisher:str



# @app.post("/book/add")
# async def add_book(book:Bookbase,db: AsyncSession = Depends(get_database)):
#     # 创建orm对象，通过用户传入的参数
#     book_obj=Book(**book.__dict__)
#     # 添加图书
#     db.add(book_obj)
#     # 提交事务
#     await db.commit()
#     return book






# 需求 修改图书信息  先查后改
# 设计思路   路径参数 书籍id：作用是查找;    请求体参数：新的数据
# @app.put("/book/update/{book_id}")
# async def update_book(book_id:int,book:Book,db:AsyncSession = Depends(get_database)):
#     # 查找图书
#     book_data = await db.get(Book,book_id)
#     # 检查图书是否存在
#     if book_data is None:
#         # 抛出异常
#        raise HTTPException(status_code=404,detail="图书不存在")
#     #重新赋值
#     book_data.bookname=book.bookname
#     book_data.author=book.author
#     book_data.price=book.price
#     book_data.publisher=book.publisher
#     # 提交事务
#     await db.commit()
#     return book_data



# 需求 删除图书  先查后删  然后提交
@app.delete("/book/delete/{book_id}")
async def delete_book(book_id:int,db:AsyncSession = Depends(get_database)):
    # 查找图书
    book_data = await db.get(Book,book_id)
    # 检查图书是否存在
    if book_data is None:
        # 抛出异常
       raise HTTPException(status_code=404,detail="图书不存在")
    # 删除图书
    db.delete(book_data)
    # 提交事务
    await db.commit()
    return {"message":"图书删除成功"}









# 启动服务器
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)