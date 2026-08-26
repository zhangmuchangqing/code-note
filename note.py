"""
Fastapi 学习笔记

路由；是url地址和处理函数之间的映射关系，它决定了当用户访问某个特定网址时
服务器应该执行那段代码来返回结果
  fast api路由定义基于python的装饰器模式
  @app（fastapi实例）.get（请求方法）("/")（请求路径）  （装饰器）
    async def 处理函数（参数1，参数2，...）:  异步处理函数
        return {"message": "返回结果"}（响应结果）
参数：
同一段接口逻辑，根据参数不同返回不同的数据
参数就是客户端发送请求时附带的额外信息和指令
参数的作用是让同一个接口能根据不同的输入，返回不同的输出，实现动态交互
  分类
    1，路径参数
        位置url路径的一部分/{参数名}
        例如：/hello/{name}
        作用；指向唯一的、特定的资源
        方法：GET
    2，查询参数    声明的参数不是路径参数时，路径操作函数会把参数自动解释为查询参数
        位置url路径的一部分?参数名=参数值
        例如：/hello?name=张三
        作用；对资源集合进行过滤、排序、分页等操作
        方法：GET
    3，请求体
        位置 http请求的消息体（body）中
        作用：创建、更新资源携带大量数据，如;jason
        方法：POST、PUT


路径参数--类型注解path
    导入fastapi模块的path函数
    @app.get("/hello/{name}")
    async def read_item(name: str = Path(...)):  
          return {"message": f"Hello {name}"}
        
path参数：
...必填参数,
default=默认值,
gt/ge(大于/大于等于)
lt/le(小于/小于等于),
description(参数描述) 
min_length(最小长度),
max_length(最大长度)  


查询参数
@app.get("/hello")
async def read_item(name: str = None):  只需要给查询函数添加形参就可以
    return {"message": f"Hello {name}"}
自己定义class base model
可以用query函数约束查询参数



请求体参数
   定义类型
   from pydantic import BaseModel
   class News(BaseModel):
    username:str
    password:str
  类型注解 (python原生) 类型
   @app.post("/news/login")
   async def login(news:News):
     return {"message": f"登录成功，用户名：{news.username}"}
   类型注解（类型注解field） 类型加约束
from pydantic import BaseModel,Field
class News(BaseModel):
    username:str     = Field(...,description="用户名")
    password:str     = Field(...,description="密码")
@app.post("/register")
async def register(news:News):
    return {"message": f"注册成功，用户名：{news.username}，密码：{news.password}"}
 


    
响应类型设置方式
  默认为json格式
  可以设置为其他格式，如xml、html等
     1.装饰器中指定响应类  （固定返回类型 html，纯文本）
     from fastapi.responses import HTMLResponse
    @app.get("/hello/{name}",response_class=HTMLResponse)
    async def read_item():
        return "<h1>Hello World123</h1>"


    
     2.返回响应对象（文件下载、图片、流式响应）  FileResponse
    from fastapi.responses import FileResponse(是fastApi的响应类，高效返回文件内容)
    @app.get("/download")
    async def download():
        return FileResponse("test.txt")




    自定义响应的数据格式
    response_model是路径操作装饰器（如@app.get、@app.post等）的关键参数，
   他通过一个Pydantic模型来严格定义和约束API端点的输出格式。
   这一机制在提供自动数据验证和序列化的同时，更是保障数据安全性的第一道防线




   fastapi 内置响应的类型
     1. JSONResponse
     2. HTMLResponse
     3. FileResponse
     4. RedirectResponse  重定向
     5. StreamingResponse  流式响应

     自定义响应数据格
from pydantic import BaseModel
class News(BaseModel):
    id:int
    username:str
    password:str
@app.get("/news/{id}",response_model=News)
async def get_news(id:int):
    return {
        "id":id,
        "username":f"用户名{id}",
        "password":"123456"

    }

    

    异常处理
        对于客户端引发的错误，应使用fatapi.httpexception来中断正常处理流程，并返回标准错误响应

        





# 中间件
   用途：日志记录、身份认证，跨域处理，响应头处理，性能监控

中间件  按代码顺序  自下而上执行
函数的顶部使用装饰器@app.middleware("http")  
@app.middleware("http")  
async def middleware(request: Request（请求）, call_next: CallNext（向下传递请求给路径处理函数）):
print









"""