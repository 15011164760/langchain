'''
Author: yangdongxu
Date: 2026-12-02 14:58:08
LastEditors: yangdongxu
LastEditTime: 2026-12-03 22:41:12
FilePath: \langchain\fastApi\main.py
'''
from fastapi import FastAPI,Path,Query,HTTPException,Depends
from typing import Union
from pydantic import BaseModel,Field
from fastapi.responses import HTMLResponse,FileResponse 
app=FastAPI()
@app.get("/")
async def read_root():
    return {"Hello": "World"}
@app.get("/hello/{name}")
async def read_root(name: str):
    return {"Hello": name}
@app.get('/book/{id}')
async def read_book(id: Union[int, str]):
    return {"book_id": id}
# 新闻id，类型为int，并且默认值为1
@app.get("/news/{id}")
async def get_news(id: int = Path(gt=0,lt=101)):
    return {"新闻分离是": id}
# 新闻分类名称为参数设计URL,分类名称长度2-10
@app.get("/newsType/{category}")
async def get_news_category(category:str=Path(min_length=2,max_length=10)):
    return {"新闻分类是": category}
@app.get('/bookPrice')
async def read_book_price(name:str=Query(min_length=5,max_length=255,description="书籍名称,长度5-255"),price: float = Query(...,description="书籍价格,范围50-1000", gt=50, lt=1000)):
    return {"name": name, "price": price}
# 请求体参数
class Book(BaseModel):
    name:str=Field(...,min_length=2,max_length=20,description="书的名字")
    author:str=Field(...,min_length=2,max_length=10,description="作者名字")
    #出版社
    factory:str=Field(default="黑马",description="出版社")
    price:float=Field(...,gt=0,lt=100,description="价格")

@app.post("/bookInfo")
async def bookInfo(book:Book):
    return {**book.model_dump(),'code':'200'}
# 响应类型html类型
@app.get("/html",response_class=HTMLResponse)
def get_html():
    return "<h1>hello world</h1>"
# 响应类型为文件格式
@app.get("/file",response_class=FileResponse)
def get_file():
    pathName="./file/logo.png"
    return FileResponse(pathName)
class CustomResponse(BaseModel):
    id: int
    title: str
    content: str
# 响应类型自定义类型
@app.get("/custom",response_model=CustomResponse)
async def get_custom(id:int):
    return {
        "id":id,
        "title":f"这是第{id}本书",
        "content":f"这是第{id}本书的内容"
    }

# 异常相应处理
@app.get("/newsBook/{id}")
async def get_news_book(id: int):
    num=[1,2,3,4,5,6]
    if id not in num:
        raise HTTPException(status_code=404,detail="新闻不存在")
    return {"id":id,"title":f"这是第{id}本书","content":f"这是第{id}本书的内容"}
#中间件 中间件可以用于处理请求和响应  多个中间件 按照注册顺序执行 自下而上执行请求 自上而下执行响应
@app.middleware("http")
async def middleware(request,call_next):
    print("请求来了1")
    response=await call_next(request)
    print("响应来了1")
    return response
@app.middleware("http")
async def middleware2(request,call_next):
    print("请求来了2")
    response=await call_next(request)
    print("响应来了2")
    return response 
@app.get('/testMiddleware')
async def test_middlware():
    return {"message":"中间件测试成功"}
# 依赖注入 抽取可复用的组件 实现代码复用 解耦且可轻松替换依赖项进行测试
async def common_parameters(
        skip:int = Query(0,gt=0),
        limit:int = Query(10,le=60)
):
    return {"skip":skip,"limit":limit}

@app.get("/user/list")
async def get_user_list(commons=Depends(common_parameters)):
    return commons

@app.get("/getnews/list")
async def get_news_list(commons=Depends(common_parameters)):
    return commons
# ORM 数据库操作 SQLAlchemy和aiomysql安装
# SQLAlchemy和aiomysql分别是干啥的：
# SQLAlchemy是Python的ORM框架，用于操作数据库；
# aiomysql是异步的MySQL驱动程序，用于连接MySQL数据库。
# pip install sqlalchemy[asyncio] aiomysql