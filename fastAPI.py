'''
fastAPI介绍
1. fastAPI是一个基于Python的Web框架，用于构建RESTful API。
2. 它提供了一个简单而强大的API构建工具，支持异步编程和依赖注入。
3. 它还支持路由、中间件、验证、授权等高级功能。 
4. 它还支持WebSocket协议，用于构建实时应用。
5. 它还支持OpenAPI规范，用于生成API文档。
6. 它还支持Swagger UI，用于可视化展示API文档。

'''
from fastapi import FastAPI
app = FastAPI()
@app.get("/")
# 定义API接口
def read_root():
    return {"Hello": "World"}       
# 定义api接口
@app.get("/users")
def get_users():
    return {"message": "Hello Users"}



# uvicorn:python中轻量级的Web服务器 ，用于运行fastAPI应用
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    