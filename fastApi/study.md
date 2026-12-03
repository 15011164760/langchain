以下为根据 `main.py` 生成的 Markdown API 文档，可直接保存为 `API.md` 或 `README.md`。

# FastAPI 示例服务 API 文档

> 来源文件：`main.py`  
> 作者：yangdongxu  
> 最后编辑时间：2026-12-03 17:24:59  
> 框架：FastAPI + Pydantic  
> 认证方式：无  
> Base URL：`http://127.0.0.1:8000`

## 1. 运行说明

### 1.1 依赖

```bash
pip install fastapi uvicorn pydantic
```

### 1.2 启动服务

```bash
uvicorn main:app --reload
```

### 1.3 在线接口文档

- Swagger UI：`http://127.0.0.1:8000/docs`
- ReDoc：`http://127.0.0.1:8000/redoc`
- OpenAPI JSON：`http://127.0.0.1:8000/openapi.json`

---

## 2. 接口总览

| 方法 | 路径                   | 说明                              |
| ---- | ---------------------- | --------------------------------- |
| GET  | `/`                    | 根路径，返回 Hello World          |
| GET  | `/hello/{name}`        | 路径参数问候接口                  |
| GET  | `/book/{id}`           | 路径参数书籍 ID，支持整数或字符串 |
| GET  | `/news/{id}`           | 新闻 ID，要求 `0 < id < 101`      |
| GET  | `/newsType/{category}` | 新闻分类名称，长度 2-10           |
| GET  | `/bookPrice`           | 查询参数：书籍名称与价格          |
| POST | `/bookInfo`            | 请求体提交书籍信息                |
| GET  | `/html`                | 返回 HTML 响应                    |
| GET  | `/file`                | 返回文件响应                      |
| GET  | `/custom`              | 返回自定义响应模型                |
| GET  | `/newsBook/{id}`       | 新闻书籍查询，含 404 异常示例     |
| GET  | `/testMiddleware`      | 中间件测试接口                    |

---

## 3. 接口详情

### 3.1 根路径

**GET `/`**

响应示例：

```json
{
	"Hello": "World"
}
```

---

### 3.2 路径参数问候

**GET `/hello/{name}`**

路径参数：

| 参数   | 位置 | 类型   | 必填 | 说明     |
| ------ | ---- | ------ | ---- | -------- |
| `name` | path | string | 是   | 问候名称 |

请求示例：

```http
GET /hello/FastAPI
```

响应示例：

```json
{
	"Hello": "FastAPI"
}
```

---

### 3.3 查询书籍 ID

**GET `/book/{id}`**

路径参数：

| 参数 | 位置 | 类型          | 必填 | 说明                      |
| ---- | ---- | ------------- | ---- | ------------------------- |
| `id` | path | int 或 string | 是   | 书籍 ID，支持整数或字符串 |

请求示例：

```http
GET /book/1001
```

响应示例：

```json
{
	"book_id": 1001
}
```

说明：该接口参数类型为 `Union[int, str]`，OpenAPI 中会体现为整数或字符串类型。

---

### 3.4 查询新闻 ID

**GET `/news/{id}`**

路径参数：

| 参数 | 位置 | 类型 | 必填 | 约束           | 说明    |
| ---- | ---- | ---- | ---- | -------------- | ------- |
| `id` | path | int  | 是   | `0 < id < 101` | 新闻 ID |

请求示例：

```http
GET /news/1
```

响应示例：

```json
{
	"新闻分离是": 1
}
```

注意：响应字段名实际为 `"新闻分离是"`，请以代码实现为准。  
注意：代码注释写有“默认值为1”，但实际 `Path(gt=0, lt=101)` 未设置默认值，因此 `id` 为必填路径参数。

---

### 3.5 新闻分类名称

**GET `/newsType/{category}`**

路径参数：

| 参数       | 位置 | 类型   | 必填 | 约束      | 说明         |
| ---------- | ---- | ------ | ---- | --------- | ------------ |
| `category` | path | string | 是   | 长度 2-10 | 新闻分类名称 |

请求示例：

```http
GET /newsType/科技
```

响应示例：

```json
{
	"新闻分类是": "科技"
}
```

---

### 3.6 查询书籍价格

**GET `/bookPrice`**

查询参数：

| 参数    | 位置  | 类型   | 必填 | 约束                | 说明     |
| ------- | ----- | ------ | ---- | ------------------- | -------- |
| `name`  | query | string | 是   | 长度 5-255          | 书籍名称 |
| `price` | query | float  | 是   | `50 < price < 1000` | 书籍价格 |

请求示例：

```http
GET /bookPrice?name=FastAPI指南&price=99.9
```

响应示例：

```json
{
	"name": "FastAPI指南",
	"price": 99.9
}
```

注意：代码中 `price` 描述为“范围50-1000”，但实际约束为 `gt=50, lt=1000`，即不包含 50 和 1000。

---

### 3.7 提交书籍信息

**POST `/bookInfo`**

请求体：`Book`

请求体字段：

| 字段      | 类型   | 必填 | 默认值   | 约束              | 说明     |
| --------- | ------ | ---- | -------- | ----------------- | -------- |
| `name`    | string | 是   | 无       | 长度 2-20         | 书名     |
| `author`  | string | 是   | 无       | 长度 2-10         | 作者名字 |
| `factory` | string | 否   | `"黑马"` | 无                | 出版社   |
| `price`   | float  | 是   | 无       | `0 < price < 100` | 价格     |

请求示例：

```json
{
	"name": "Python入门",
	"author": "张三",
	"factory": "黑马",
	"price": 59.9
}
```

响应示例：

```json
{
	"name": "Python入门",
	"author": "张三",
	"factory": "黑马",
	"price": 59.9,
	"code": "200"
}
```

说明：响应中额外返回 `code` 字段，值为字符串 `"200"`。

---

### 3.8 HTML 响应

**GET `/html`**

响应类型：`text/html`

响应示例：

```html
<h1>hello world</h1>
```

---

### 3.9 文件响应

**GET `/file`**

响应类型：文件响应 `FileResponse`

返回文件：

```text
./file/logo.png
```

说明：

- 文件路径相对于服务启动时的工作目录。
- 需确保 `./file/logo.png` 存在，否则可能返回 500 或文件不存在错误。
- 响应 Content-Type 根据文件扩展名推断，通常为 `image/png`。

---

### 3.10 自定义响应模型

**GET `/custom`**

查询参数：

| 参数 | 位置  | 类型 | 必填 | 说明    |
| ---- | ----- | ---- | ---- | ------- |
| `id` | query | int  | 是   | 书籍 ID |

请求示例：

```http
GET /custom?id=3
```

响应模型：`CustomResponse`

响应示例：

```json
{
	"id": 3,
	"title": "这是第3本书",
	"content": "这是第3本书的内容"
}
```

---

### 3.11 新闻书籍查询与异常处理

**GET `/newsBook/{id}`**

路径参数：

| 参数 | 位置 | 类型 | 必填 | 说明        |
| ---- | ---- | ---- | ---- | ----------- |
| `id` | path | int  | 是   | 新闻书籍 ID |

允许的 ID：`[1, 2, 3, 4, 5, 6]`

成功请求示例：

```http
GET /newsBook/1
```

成功响应示例：

```json
{
	"id": 1,
	"title": "这是第1本书",
	"content": "这是第1本书的内容"
}
```

失败请求示例：

```http
GET /newsBook/7
```

失败响应示例：

```json
{
	"detail": "新闻不存在"
}
```

HTTP 状态码：`404 Not Found`

---

### 3.12 中间件测试

**GET `/testMiddleware`**

响应示例：

```json
{
	"message": "中间件测试成功"
}
```

中间件说明：

代码中注册了两个 HTTP 中间件：

1. `middleware`
2. `middleware2`

按代码注释，多个中间件“自下而上执行请求，自上而下执行响应”。  
按当前注册顺序，访问接口时预期日志顺序为：

```text
请求来了2
请求来了1
响应来了1
响应来了2
```

---

## 4. 数据模型

### 4.1 Book

用于 `POST /bookInfo` 请求体。

| 字段      | 类型   | 必填 | 默认值   | 约束              | 说明     |
| --------- | ------ | ---- | -------- | ----------------- | -------- |
| `name`    | string | 是   | 无       | 长度 2-20         | 书的名字 |
| `author`  | string | 是   | 无       | 长度 2-10         | 作者名字 |
| `factory` | string | 否   | `"黑马"` | 无                | 出版社   |
| `price`   | float  | 是   | 无       | `0 < price < 100` | 价格     |

示例：

```json
{
	"name": "Python入门",
	"author": "张三",
	"factory": "黑马",
	"price": 59.9
}
```

### 4.2 CustomResponse

用于 `GET /custom` 响应模型。

| 字段      | 类型   | 必填 | 说明 |
| --------- | ------ | ---- | ---- |
| `id`      | int    | 是   | ID   |
| `title`   | string | 是   | 标题 |
| `content` | string | 是   | 内容 |

示例：

```json
{
	"id": 1,
	"title": "这是第1本书",
	"content": "这是第1本书的内容"
}
```

---

## 5. 错误响应

### 5.1 参数校验失败

当路径参数或查询参数不符合约束时，FastAPI 默认返回 `422 Unprocessable Entity`。

示例：

```json
{
	"detail": [
		{
			"type": "greater_than",
			"loc": ["path", "id"],
			"msg": "Input should be greater than 0",
			"input": "0",
			"ctx": {
				"gt": 0
			}
		}
	]
}
```

### 5.2 自定义 404

`GET /newsBook/{id}` 中，当 `id` 不在 `[1,2,3,4,5,6]` 时返回：

```json
{
	"detail": "新闻不存在"
}
```

HTTP 状态码：`404`

### 5.3 文件不存在

`GET /file` 依赖 `./file/logo.png` 文件存在。若文件缺失，可能返回服务器错误。

---

## 6. 已知问题与建议

1. **函数名重复**
   - `/` 与 `/hello/{name}` 的处理函数都命名为 `read_root`。
   - 虽然路由路径不同，不会直接冲突，但 OpenAPI 的 `operationId` 可能重复。
   - 建议将 `/hello/{name}` 的处理函数重命名为 `read_hello`。

2. **`/news/{id}` 注释与实际不一致**
   - 注释写“默认值为1”，但实际未设置默认值，`id` 为必填路径参数。
   - 如需默认值，应调整接口设计或文档说明。

3. **`/bookPrice` 价格描述与约束不一致**
   - 描述为“范围50-1000”，实际约束为 `50 < price < 1000`。
   - 即 `50` 和 `1000` 均不合法，建议统一描述为“大于50且小于1000”。

4. **文件路径依赖工作目录**
   - `/file` 使用相对路径 `./file/logo.png`。
   - 生产环境建议使用绝对路径或配置项管理静态文件目录。

5. **中间件顺序**
   - 当前日志顺序取决于注册顺序，建议在生产环境中增加结构化日志和请求 ID。
