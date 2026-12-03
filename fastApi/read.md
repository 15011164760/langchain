<!--
 * @Author: yangdongxu
 * @Date: 2026-12-03 10:19:27
 * @LastEditors: yangdongxu
 * @LastEditTime: 2026-12-03 10:24:02
 * @FilePath: /filetds/Users/wlh/pro/langchain/fastApi/read.md
-->

# 使用fastapi

### 安装

```bash
# 安装fastapi
pip install fastapi

# 安装uvicorn
pip install uvicorn
```

### 启动

```bash
# 启动
uvicorn main:app --reload
```

### 请求

```bash
# 请求
curl -X POST "http://127.0.0.1:8000/chat" -H  "accept: application/json" -H  "Content-Type: application/json" -d "{\"prompt\":\"你好\"}"
```

### 使用方式和http请求一样

示例代码 get post

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
```

### 传递参数get post

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

@app.post("/items/")
def create_item(name: str = Form(...), price: float = Form(...)):
    return {"name": name, "price": price}
```
