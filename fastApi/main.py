'''
Author: yangdongxu
Date: 2026-12-02 14:58:08
LastEditors: yangdongxu
LastEditTime: 2026-12-02 19:09:51
FilePath: /filetds/Users/wlh/pro/langchain/fastApi/main.py
'''
from fastapi import FastAPI,Path,Query
from typing import Union
from pydantic import BaseModel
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
    name:str
    author:str
    #出版社
    factory:str
    price:float

@app.post("/bookInfo")
async def bookInfo(book:Book):
    return book

