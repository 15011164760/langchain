'''
Author: yangdongxu
Date: 2026-12-02 14:58:08
LastEditors: yangdongxu
LastEditTime: 2026-12-09 16:43:29
FilePath: /filetds/Users/wlh/pro/langchain/fastApi/main.py
'''
# macbook wlh@wlhdeMacBook-Pro ~ % ~/.local/mysql/mysqlctl.sh start 启动数据库mysql
# window:net start MySQL80
import datetime

from fastapi import FastAPI,Path,Query,HTTPException,Depends
# 导入SQLAlchemy异步扩展中的create_async_engine函数，用于创建异步数据库引擎
# 导入SQLAlchemy相关的模块，如DateTime、Float、String、func、String、Float、select等
from sqlalchemy import DateTime, Float, String, func,String,Float,select  # 导入SQLAlchemy的数据类型和函数
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession  # 导入异步SQLAlchemy的相关组件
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
# 4. 创建异步会话工厂
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,   # 绑定数据库引擎
    class_=AsyncSession,  # 使用异步会话类
    # 可选参数 其他会话配置
    expire_on_commit=False,  # 提交后会话不过期，不会重新查询数据库
    )
# 5. 创建数据库会话依赖项
async def get_db_session():
    async with AsyncSessionLocal() as session:
        try:
            yield session  # 返回数据库会话给路由处理函数
            await session.commit()  # 提交事务，确保数据持久化
        except Exception as e:
            await session.rollback()  # 回滚事务，确保数据库一致性
            raise e
        finally:
            await session.close()  # 关闭会话，释放资源
            print("数据库会话已关闭")
@app.get("/book/books")
async def get_books(db: AsyncSession = Depends(get_db_session)):
    # 查询所有书籍
    result = await db.execute(select(Book)) # 执行查询语句
    # book = result.scalars().all() # 提取所有结果
    # book=result.scalars().first() # 提取第一个结果
    book=await db.get(Book,3) # 获取单条数据 -》根据主键查询
    return book
# 根据路径参数书籍id查询书籍信息
@app.get("/book/get_book/{book_id}")
async def get_book(book_id: int, db: AsyncSession = Depends(get_db_session)):
    # 查询书籍
    result = await db.execute(select(Book).where(Book.id == book_id)) # 执行查询语句
    book = result.scalar_one_or_none() # 提取单条结果，若不存在则返回None
    return book
# 需求：条件 价格大于等于200
@app.get("/book/get_book_by_price")
async def get_book_by_price(db: AsyncSession = Depends(get_db_session)):
    # 查询书籍
    result = await db.execute(select(Book).where(Book.price >= 200)) # 执行查询语句
    book = result.scalars().all() # 提取所有结果
    return book
@app.get("/book/search_book")
#ORM-数据库操作-查询条件-模糊&与非&包含.py
async def search_book(db: AsyncSession = Depends(get_db_session)):
    # 需求： 作者以曹开头的书籍信息
    #like("") 模糊查询。%任意个字符 _一个单个字符
    # result = await db.execute(select(Book).where(Book.author.like("曹%"))) # 执行查询语句
    # & | ~ 逻辑运算符 and or not
    # result=await db.execute(select(Book).where((Book.author.like("曹%"))|(Book.price>=200))) # 执行查询语句
    id_list=[1,2,6]
    # in_ 操作符 查询作者在列表中的书籍信息
    result=await db.execute(select(Book).where((Book.id.in_(id_list)))) # 执行查询语句
    book = result.scalars().all() # 提取所有结果
    return book
# ORM-数据库操作-聚合查询.py
@app.get("/book/get_book_count")
async def get_book_count(db: AsyncSession = Depends(get_db_session)):
    # 聚合查询 select (func.方法名（模型类.属性）)
    # result = await db.execute(select(func.count(Book.id)))   # count(Book.id) 统计书籍总数量
    # result = await db.execute(select(func.max(Book.price)))  # max(Book.price) 查询最高价格
    # result = await db.execute(select(func.sum(Book.price)))  # sum(Book.price) 计算所有书籍价格总和
    result = await db.execute(select(func.avg(Book.price)))  # avg(Book.price) 计算所有书籍平均价格
    book_count = result.scalar() # 用来提取一个数值 -》标量值
    return book_count

# ORM-数据库操作-分页查询.py
@app.get("/book/get_book_page")
async def get_book_page(page:int=1,page_size:int=3,db: AsyncSession = Depends(get_db_session)):
    # 分页查询 offset() limit()
    skip=(page-1)*page_size # 跳过条数
    # offset 跳过条数 limit 限制条数
    result = await db.execute(select(Book).offset(skip).limit(page_size)) # 执行查询语句
    books = result.scalars().all() # 提取所有结果
    return books
