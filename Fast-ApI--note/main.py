from fastapi import FastAPI ,Path,Query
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




# 启动服务器
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)