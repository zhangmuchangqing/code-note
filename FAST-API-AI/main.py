from fastapi import FastAPI

app = FastAPI()


# 服务器在定义 url的时候，用了什么method 那么客户端在请求这个url



@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

