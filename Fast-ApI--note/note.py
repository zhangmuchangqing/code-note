"""
Fastapi 学习笔记
FastAPI = 写最少的代码，获得最快的性能、自动校验、自动文档、完整的类型提示。 
特别适合前后端分离的 API 服务开发。
核心函数  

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

        





# 中间件   控制所有请求的通用代码
   用途：日志记录、身份认证，跨域处理，响应头处理，性能监控

多个中间件  按代码顺序  自下而上执行
函数的顶部使用装饰器@app.middleware("http")  
@app.middleware("http")  
async def middleware(request: Request（请求）, call_next: CallNext（向下传递请求给路径处理函数）):



@app.middleware("http")
async def middleware1(request,call_next):
    print("中间件1  开始")
    response=await call_next(request)   # 异步函数   异步执行的代码 
    print("中间件1  结束")
    return response 


@app.middleware("http")
async def middleware2(request,call_next):
    print("中间件2  开始")
    response=await call_next(request)   # 异步函数   异步执行的代码 
    print("中间件2 结束")
    return response 


依赖注入  在指定的地方看需求
    使用依赖注入系统来共享通用逻辑，减少代码重复
  用途 处理请求参数  共享业务逻辑   共享数据库连接   安全和认证
    

    依赖项：可重用的组件（函数/类），负责提供某种功能或数据
    注入：Fsat  api 自动帮你调用依赖项，并将结果“注入”到需要的地方。

    依赖写法
    创建依赖项   （封装通用的函数）
    导入Depends    from fastapi import Depends
    声明依赖项        在路由函数的参数中用Depends()调用封装的通用函数





ORM

对象关系映射   
概念：
是一种编程技术,用于在面向对象编程语言和关系型数据库之间建立映射 
他允许开发者通过操作对象的方式与数据库交互，而无需直接编写复杂的sql语句
优势：
减少重复的sql代码
代码更简洁易读
自动处理数据库事务
自动防止sql注入攻击
分类：
 
 Django ORM
Tortoise ORM


问题：为啥要下载sqlalchemy[asyncio]这个包而不是sqlalchemy
解答：
    因为fastapi是异步框架，而sqlalchemy是同步框架，
    所以要下载sqlalchemy[asyncio]这个包，才能在fastapi中使用sqlalchemy







sqlalchemy orm  使用流程
    安装sqlalchemy[asyncio]  aiomysql
    创建数据库  create database 表名
定义数据库表对应的模型类   基类+表对应的模型类
        1.创建数据库引擎    使用 create_async_engine(创建异步引擎)
        2.创建异步类，创建书籍类
建表   定义函数建表  fastAPI  启动的时候调用建表的函数

        1.从连接池获取异步连接，开启事务，执行ORM操作
        2.Fastapi应用启动时，创建数据库表


路由匹配中使用ORM

 
核心：创建依赖性，使用Depends注入到处理函数中

过程
create_async_engine(URL)           → 创建引擎（银行大楼）
        ↓
async_sessionmaker(engine)         → 创建会话工厂（窗口调度中心）
        ↓
async with AsyncSessionLocal() as session:  → 开一个窗口
        ↓
        yield session              → 把窗口交给路由函数（db 参数）
        ↓
        db.execute(...) / db.add(...)  → 在这个窗口办业务
        ↓
        commit() / rollback()      → 办完确认或取消
        ↓
        close()                    → 关窗，归还连接池

问题：AsyncSession类的作用
解答：就是你在代码中操作数据库的"双手"，所有增删改查都必须通过它来完成。







操作数据

查询


核心语句  ：await db.execute(要查表的模型类)，返回一个ORM对象


从ORM对象中获取数据
查询所有数据  ：result.scalars().all()
查询第一条数据  ：result.scalar().first()   get（模型类，主键值）

条件查询
    语句
    select(要查询的模型类).where(条件1,条件2,条件3)
    条件
        比较判断 ==;>;<;>=;<=等
        模糊查询 like     %零个、一个或多个字符     _一个字符   .like("条件")
        与非查询 and;or;not或&，|，~等            （条件）|（条件）
        包含查询 in_()     模型类.字段.in_(列表)
    
        

聚合查询
   select（ 语句func.方法（模型类.属性））
    count()  统计行数量
    sum()  求和
    avg()  求平均值
    max()  求最大值
    min()  求最小值

    
分页查询

select().offset().limit()
offset:跳过的记录数
limit：返回的记录数

offset值 = （当前页-1）*每页记录数









新增
核心步骤：定义orm对象   添加对象到事务：add（对象）  commit 提交到数据库
# 请求体参数
class Bookbase(BaseModel):
    id:int
    bookname:str
    author:str
    price:float
    publisher:str



@app.post("/book/add")
async def add_book(book:Bookbase,db: AsyncSession = Depends(get_database)):
    # 创建orm对象，通过用户传入的参数
    book_obj=Book(**book.__dict__)
    # 添加图书
    db.add(book_obj)
    # 提交事务
    await db.commit()
    return book






更新

核心步骤
查询get 属性重新赋值 commit提交到数据库

# 需求 修改图书信息  先查后改
# 设计思路   路径参数 书籍id：作用是查找;    请求体参数：新的数据
@app.put("/book/update/{book_id}")
async def update_book(book_id:int,book:Book,db:AsyncSession = Depends(get_database)):
    # 查找图书
    book_data = await db.get(Book,book_id)
    # 检查图书是否存在
    if book_data is None:
        # 抛出异常
       raise HTTPException(status_code=404,detail="图书不存在")
    #重新赋值
    book_data.bookname=book.bookname
    book_data.author=book.author
    book_data.price=book.price
    book_data.publisher=book.publisher
    # 提交事务
    await db.commit()
    return book_data





删除
核心步骤类似于更新  先查后删  然后提交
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







# ============================================================
# RESTful API 学习笔记
# ============================================================

RESTful API

一、什么是 RESTful
    REST（Representational State Transfer）是一种 API 设计风格，不是协议也不是标准。
    核心思想：URL 定位资源，HTTP 方法描述操作。


二、6 个核心原则
    1. 客户端-服务器分离：前端只管展示，后端只管数据，互不依赖
    2. 无状态：每次请求独立，服务器不保存客户端状态，每次请求都要带完整认证信息（如 Token）
    3. 可缓存：GET 请求结果可以被缓存，提升性能
    4. 统一接口：用统一的 URL 命名 + HTTP 方法，风格一致
    5. 分层系统：客户端不知道背后有几层（Nginx → 应用 → 数据库），每层独立
    6. 按需代码（可选）：服务器可返回可执行代码，很少用


三、HTTP 方法（RESTful 五大操作）

    | 方法    | 对应 SQL         | 用途       | 安全  | 幂等  |
    |---------|------------------|------------|:-----:|:-----:|
    | GET     | SELECT           | 查询资源   |  ✅   |  ✅   |
    | POST    | INSERT           | 新增资源   |  ❌   |  ❌   |
    | PUT     | UPDATE（全量）    | 完整替换   |  ❌   |  ✅   |
    | PATCH   | UPDATE（部分）    | 部分修改   |  ❌   |  ❌   |
    | DELETE  | DELETE           | 删除资源   |  ❌   |  ✅   |

    安全（Safe）：只读不写，不会改变服务器数据。只有 GET 是安全的。
    幂等（Idempotent）：同样的请求执行 1 次和 100 次，结果一样。
        GET    → ✅ 幂等（查多少次都一样）
        PUT    → ✅ 幂等（改多少次结果一样）
        DELETE → ✅ 幂等（删一次和删一百次，最终都是不存在）
        POST   → ❌ 不幂等（每次新增都创建新记录，id 不同）
        PATCH  → ❌ 不幂等（每次加 1，加 100 次就加了 100）


四、URL 设计规范

    ✅ 正确示范：
    GET    /books                # 查所有书
    GET    /books/1              # 查 id=1 的书
    POST   /books                # 新增书
    PUT    /books/1              # 完整更新
    PATCH  /books/1              # 部分更新
    DELETE /books/1              # 删除

    嵌套资源：
    GET    /books/1/comments     # 查书1的所有评论
    POST   /books/1/comments     # 在书1下新增评论
    DELETE /books/1/comments/3   # 删除书1的评论3

    ❌ 错误示范：
    GET    /getBook?id=1          # 动词进了 URL
    POST   /book/create           # 动作进了 URL
    GET    /book/1?action=delete  # 用 GET 做删除

    命名规则：
    - 用名词，不用动词
    - 用复数，不用单数（/books 而不是 /book）
    - 用小写，不用大写
    - 用连字符 -，不用下划线 _
    - 层级不要超过 3 层


五、HTTP 状态码

    | 状态码 | 含义                    | 场景                       |
    |--------|-------------------------|----------------------------|
    | 200    | OK                      | GET/PUT/PATCH 成功         |
    | 201    | Created                 | POST 新增成功              |
    | 204    | No Content              | DELETE 删除成功（无返回体） |
    | 400    | Bad Request             | 参数校验失败               |
    | 401    | Unauthorized            | 未登录                     |
    | 403    | Forbidden               | 没权限                     |
    | 404    | Not Found               | 资源不存在                 |
    | 409    | Conflict                | 资源冲突（如重复创建）     |
    | 422    | Unprocessable Entity    | 参数格式正确但语义错误     |
    | 500    | Internal Server Error   | 服务器内部错误             |


六、查询参数（过滤、排序、分页）

    # 过滤
    GET /books?author=鲁迅
    GET /books?min_price=50&max_price=100

    # 分页
    GET /books?page=1&page_size=10
    GET /books?offset=0&limit=10

    # 排序
    GET /books?sort=price          # 升序
    GET /books?sort=-price         # 降序

    # 搜索
    GET /books?keyword=西游记

    # 字段筛选
    GET /books?fields=id,bookname,price

    # 组合使用
    GET /books?author=鲁迅&sort=-price&page=1&page_size=10


七、PUT vs PATCH 区别

    PUT：完整替换，所有字段都要传
    原始数据：{"id": 1, "bookname": "西游记", "author": "吴承恩", "price": 59.9}
    PUT /books/1  {"bookname": "西游记传", "author": "吴承恩"}
    结果：price 没了！（被覆盖为空）

    PATCH：部分更新，只传要改的字段
    PATCH /books/1  {"bookname": "西游记传"}
    结果：只改了 bookname，price 还在


八、FastAPI RESTful 完整示例

    from fastapi import FastAPI, HTTPException, Query, Depends
    from sqlalchemy.ext.asyncio import AsyncSession

    app = FastAPI()

    # ========== 查询列表（支持过滤和分页）==========
    @app.get("/books")
    async def get_books(
        author: str = None,
        min_price: float = None,
        max_price: float = None,
        page: int = Query(1, ge=1),
        page_size: int = Query(10, ge=1, le=100),
        db: AsyncSession = Depends(get_database)
    ):
        query = select(Book)
        if author:
            query = query.where(Book.author == author)
        if min_price is not None:
            query = query.where(Book.price >= min_price)
        if max_price is not None:
            query = query.where(Book.price <= max_price)
        query = query.offset((page - 1) * page_size).limit(page_size)
        result = await db.execute(query)
        return result.scalars().all()

    # ========== 查询单条 ==========
    @app.get("/books/{book_id}")
    async def get_book(book_id: int, db: AsyncSession = Depends(get_database)):
        book = await db.get(Book, book_id)
        if not book:
            raise HTTPException(status_code=404, detail="图书不存在")
        return book

    # ========== 新增 ==========
    @app.post("/books", status_code=201)
    async def create_book(book: BookCreate, db: AsyncSession = Depends(get_database)):
        book_obj = Book(**book.model_dump())
        db.add(book_obj)
        await db.commit()
        await db.refresh(book_obj)
        return book_obj

    # ========== 完整更新 ==========
    @app.put("/books/{book_id}")
    async def update_book(book_id: int, book: BookUpdate, db: AsyncSession = Depends(get_database)):
        old_book = await db.get(Book, book_id)
        if not old_book:
            raise HTTPException(status_code=404, detail="图书不存在")
        for key, value in book.model_dump().items():
            setattr(old_book, key, value)
        await db.commit()
        return old_book

    # ========== 部分更新 ==========
    @app.patch("/books/{book_id}")
    async def partial_update_book(book_id: int, book: BookPartialUpdate, db: AsyncSession = Depends(get_database)):
        old_book = await db.get(Book, book_id)
        if not old_book:
            raise HTTPException(status_code=404, detail="图书不存在")
        update_data = book.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(old_book, key, value)
        await db.commit()
        return old_book

    # ========== 删除 ==========
    @app.delete("/books/{book_id}", status_code=204)
    async def delete_book(book_id: int, db: AsyncSession = Depends(get_database)):
        book = await db.get(Book, book_id)
        if not book:
            raise HTTPException(status_code=404, detail="图书不存在")
        await db.delete(book)
        await db.commit()
        return None


九、常见反模式

    | ❌ 反模式                   | ✅ 正确              |
    |----------------------------|----------------------|
    | /api/getBooks              | GET /books           |
    | /api/createBook            | POST /books          |
    | /api/deleteBook?id=1       | DELETE /books/1      |
    | GET /books/delete/1        | DELETE /books/1      |
    | /api/book/1（单数）         | /books/1（复数）      |
    | 所有接口都用 POST           | 按语义用不同方法      |
    | 永远返回 200，错误放 body   | 用正确的 HTTP 状态码  |


十、核心总结

    1. URL 是名词，方法是动词
    2. URL 用复数小写，连字符分隔
    3. GET 查、POST 增、PUT 改全量、PATCH 改部分、DELETE 删
    4. GET 安全幂等，POST 都不，PUT/DELETE 不安全但幂等，PATCH 不安全不幂等
    5. 状态码正确反映结果：200/201/204/400/401/403/404/500
    6. 查询参数做过滤、排序、分页
    7. 嵌套资源表示层级关系
    8. 无状态，每次请求带完整认证信息
    9. 版本控制：/v1/books 或请求头
    10. 返回 JSON，字段名用小驼峰或下划线，统一即可


    















    
"""