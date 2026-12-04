'''
Author: yangdongxu
Date: 2026-12-02 14:58:08
LastEditors: yangdongxu
LastEditTime: 2026-12-04 11:34:25
FilePath: /filetds/Users/wlh/pro/langchain/fastApi/mainpartOne.py
'''
# macbook wlh@wlhdeMacBook-Pro ~ % ~/.local/mysql/mysqlctl.sh start 启动数据库mysql
# window:net start MySQL80
import datetime

from fastapi import FastAPI,Path,Query,HTTPException,Depends
# 导入SQLAlchemy异步扩展中的create_async_engine函数，用于创建异步数据库引擎
from sqlalchemy import DateTime, Float, String, func
from sqlalchemy.ext.asyncio import create_async_engine
# 导入SQLAlchemy ORM中的基础类、类型映射和列映射功能
from sqlalchemy.orm import DeclarativeBase, declarative_base,Mapped,mapped_column

app=FastAPI()
@app.get("/")
async def read_root():
    return {"Hello": "World"}

# ORM 数据库操作 SQLAlchemy和aiomysql安装
# SQLAlchemy和aiomysql分别是干啥的：
# SQLAlchemy是Python的ORM框架，用于操作数据库；
# aiomysql是异步的MySQL驱动程序，用于连接MySQL数据库。
# pip install sqlalchemy[asyncio] aiomysql

# 1.创建异步数据库引擎，连接到MySQL数据库
ASYNC_DATABASE_URL = "mysql+aiomysql://root:123456@localhost:3306/FASTAPI?charset=utf8"
async_engine = create_async_engine(
    ASYNC_DATABASE_URL, 
    echo=True, # 可选参数 打印SQL日志
    pool_size=5, # 可选参数 连接池大小
    max_overflow=10, # 可选参数 允许额外的连接数，连接池最大溢出数
    )
# 2.定义模型类： 基类+表对应模型类
# 基类： 创建时间/更新时间；书籍表：id/书名称/作者/价格/出版社
class Base(DeclarativeBase):
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now(), comment="创建时间") # type: ignore
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=func.now(), onupdate=func.now(), comment="更新时间") # type: ignore
class Book(Base):
    __tablename__ = "books"  # 表名
    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True,comment="书籍ID") # type: ignore
    bookname: Mapped[str] = mapped_column(String(255),comment="书籍名称") # type: ignore
    author: Mapped[str] = mapped_column(String(255),comment="作者") # type: ignore
    price: Mapped[float] = mapped_column(Float,comment="价格") # type: ignore
    publisher: Mapped[str] = mapped_column(String(255),comment="出版社") # type: ignore
# 3. 建表：定义函数建表-》FastAPI启动的时候调用建表函数
async def create_tables():
    #获取异步引擎，创建事务 建表
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all) # Base 模型类的元数据创建  # type: ignore
@app.on_event("startup")
async def startup_event():
    await create_tables()  # 启动时创建表
    print("表已创建")