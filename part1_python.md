下面是给你（前端背景）准备的 **Python 阶段 01 全套学习代码**。每个文件都能直接 `python xxx.py` 跑，注释里带 **前端类比**，最后两个是实战任务。

---

## 0. 目录结构

```
python-learning/
├── 01_basics.py
├── 02_control_flow.py
├── 03_data_structures.py
├── 04_functions.py
├── 05_oop.py
├── 06_exceptions_files.py
├── 07_regex_decorator_generator.py
├── 08_typing_pytest.py
├── contacts/                 # 实战1：命令行通讯录
│   ├── __init__.py
│   ├── storage.py
│   ├── book.py
│   └── main.py
├── logs/                     # 实战2 的样例日志
│   └── access.log
├── log_analyzer.py           # 实战2：日志分析
└── tests/
    └── test_book.py
```

环境（一次搞定）：

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pytest
pip freeze > requirements.txt    # 类比 package.json
```

---

## 1. `01_basics.py` — 变量 / 类型 / 运算符

```python
"""基础语法。类比：TS 的变量声明 + 基本运算。"""

# ---------- 变量与类型（动态类型，但可以写注解） ----------
name: str = "Alice"
age: int = 30
height: float = 1.68
is_active: bool = True
nothing = None                      # 类比 JS 的 null

print(type(name))                   # <class 'str'>，类比 typeof
print(isinstance(name, str))        # True，类比 name instanceof String

# ---------- 运算符 ----------
print(7 / 2)      # 3.5   / 永远是浮点
print(7 // 2)     # 3     整除，Python 独有
print(7 % 2)      # 1
print(2 ** 10)    # 1024  幂，类比 Math.pow
print(True and False, True or False, not True)   # 用单词不用 && || !

# ---------- 字符串 ----------
s = "Hello, Python"
print(s.upper(), s.lower(), s.strip())     # 类比 toUpperCase / toLowerCase / trim
print(s.replace("Python", "World"))        # 类比 replaceAll
print(s.split(", "))                       # ['Hello', 'Python']，类比 split
print("-".join(["a", "b", "c"]))           # a-b-c
print(s[0], s[-1], s[1:4], s[::-1])        # 支持负索引、切片、反转

# f-string（类比模板字符串 `Hello ${name}`）
print(f"{name} is {age}, next year {age + 1}")
print(f"{3.14159:.2f}")                    # 3.14，格式化
print(f"{age:>5}")                         # 右对齐宽度 5

# ---------- 真假值陷阱（前端会踩） ----------
print(bool(""), bool("0"), bool([]), bool({}), bool(0))  # 全是 False
print(bool("0"))                                         # True，非空字符串就是真

# ---------- == 与 is ----------
a = [1, 2]
b = [1, 2]
print(a == b)     # True   值相等
print(a is b)     # False  不是同一个对象（类比 Object.is 引用比较）

if __name__ == "__main__":
    # 练习：
    # 1) 输入一个秒数，输出 "x小时y分z秒"
    # 2) 判断一个字符串是不是回文（用切片 s[::-1]）
    # 3) 用 f-string 输出一个对齐的 3 列表格
    pass
```

---

## 2. `02_control_flow.py` — 分支、循环、推导式

```python
"""控制流 + 推导式。推导式 ≈ map/filter 的语法糖，一定要练熟。"""

# ---------- 分支 ----------
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
print(grade)

# 三元表达式，类比 cond ? a : b
level = "优秀" if score >= 85 else "普通"
print(level)

# ---------- 循环 ----------
for i in range(3):          # 0 1 2，类比 for(let i=0;i<3;i++)
    print(i)

fruits = ["apple", "banana", "cherry"]
for idx, fruit in enumerate(fruits, start=1):   # 类比 forEach((v, i))
    print(idx, fruit)

for a, b in zip([1, 2, 3], ["x", "y", "z"]):    # 并行遍历
    print(a, b)

# while + break / continue（有 else 子句：循环没被 break 才执行）
n = 0
while n < 5:
    n += 1
    if n == 3:
        continue
    if n == 5:
        break
else:
    print("不会执行，因为被 break 了")

# ---------- 列表推导式（重点） ----------
nums = [1, 2, 3, 4, 5, 6]
squares = [x * x for x in nums]                      # 类比 nums.map(x => x*x)
evens = [x for x in nums if x % 2 == 0]              # 类比 nums.filter(...)
pairs = [(x, y) for x in range(2) for y in range(2)] # 嵌套，顺序同 for

# 字典推导式
square_map = {x: x * x for x in range(5)}
# 集合推导式
unique_len = {len(w) for w in ["a", "bb", "cc", "ddd"]}
# 生成器表达式：() 是惰性的，不占内存（大数据用它）
total = sum(x * x for x in range(1000000))

print(squares, evens, pairs, square_map, unique_len, total)

if __name__ == "__main__":
    # 练习：
    # 1) 打印 1~100 里所有能被 3 或 5 整除的数（一行推导式）
    # 2) 用推导式把 [{"name":"a","age":1}, ...] 转成 {name: age} 字典
    # 3) 用推导式统计一段文本里每个单词出现的次数
    pass
```

---

## 3. `03_data_structures.py` — 五大容器

```python
"""str / list / tuple / dict / set。dict 是最重要的，AI 代码里到处都是。"""
import copy

# ---------- list：可变，类比 Array ----------
arr = [3, 1, 2]
arr.append(4)          # push
arr.insert(0, 0)       # unshift
arr.pop()              # pop
arr.sort()             # 原地排序
arr_sorted = sorted(arr, reverse=True)   # 返回新列表
print(arr, arr_sorted)
print(arr[1:3], arr[-1], len(arr))
print(1 in arr)        # 类比 includes

# ---------- tuple：不可变，可作 dict 的 key ----------
point = (10, 20)
x, y = point           # 解构，类比 const [x, y] = point
print(x, y)

# ---------- dict：键值对，类比 Object / Map ----------
user = {"name": "Tom", "age": 18}
user["email"] = "tom@x.com"          # 新增/修改
print(user.get("phone", "N/A"))      # 安全取值，类比 ?.  + 默认值
print(user.get("name"))
for k, v in user.items():
    print(k, v)
print(list(user.keys()), list(user.values()))

merged = {**user, "age": 20}         # 展开合并（3.9+ 也可用 user | {"age": 20}）
print(merged)

# ---------- set：去重 + 集合运算 ----------
s1 = {1, 2, 3}
s2 = {3, 4}
print(s1 | s2, s1 & s2, s1 - s2)     # 并 交 差
print(len(set([1, 1, 2, 2, 3])))     # 3

# ---------- 深浅拷贝（前端必踩坑） ----------
a = [[1, 2], [3, 4]]
b = a                 # 同一引用
c = a.copy()          # 浅拷贝：外层新对象，内层还是共享
d = copy.deepcopy(a)  # 深拷贝
a[0][0] = 999
print(b[0][0], c[0][0], d[0][0])     # 999 999 1  ← 看清这个结果

if __name__ == "__main__":
    # 练习：
    # 1) 两个列表求交集/差集/并集（用 set）
    # 2) 统计一段文本里出现次数最多的 3 个单词
    # 3) 把嵌套 dict 拍平成 "a.b.c": value 的形式
    pass
```

---

## 4. `04_functions.py` — 函数、参数、作用域、Lambda

```python
"""函数。Python 没有函数提升的坑，但参数机制比 JS 丰富，重点看 *args / **kwargs。"""

# ---------- 参数五种形态 ----------
def greet(name: str, greeting: str = "Hello") -> str:   # 默认参数
    return f"{greeting}, {name}"

def sum_all(*args: int) -> int:          # 可变位置参数 → tuple，类比 ...args
    return sum(args)

def make_user(**kwargs):                 # 可变关键字参数 → dict，类比 {...obj}
    return {"id": 1, **kwargs}

def create(name, *, age=0, active=True): # * 之后是 keyword-only，必须用关键字传
    return name, age, active

print(greet("Ann"))
print(sum_all(1, 2, 3))
print(make_user(name="Ann", age=18))
print(create("Ann", age=20))
# print(create("Ann", 20))   # ❌ TypeError

# 注意：默认参数别用可变对象（经典坑）
def bad(item, bucket=[]):        # ❌ 所有调用共享同一个 list
    bucket.append(item)
    return bucket

def good(item, bucket=None):     # ✅
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

# ---------- 作用域 LEGB ----------
count = 0
def outer():
    count = 1
    def inner():
        nonlocal count      # 修改外层函数的变量
        count += 1
        return count
    return inner()

def bump_global():
    global count            # 修改模块级变量
    count += 1

# ---------- Lambda + 排序 key（超常用） ----------
users = [{"name": "a", "age": 30}, {"name": "b", "age": 18}]
users.sort(key=lambda u: u["age"])                 # 类比 (a,b) => ...
print(sorted(users, key=lambda u: -u["age"]))      # 降序

words = ["apple", "fig", "banana"]
print(sorted(words, key=len))

# ---------- 闭包 ----------
def counter():
    n = 0
    def inc():
        nonlocal n
        n += 1
        return n
    return inc

c = counter()
print(c(), c(), c())    # 1 2 3

if __name__ == "__main__":
    # 练习：
    # 1) 写一个 safe_div(a, b, default=0) 除零返回 default
    # 2) 用 lambda + sorted 按「名字长度 + 字母序」排序
    # 3) 写一个 make_multiplier(n) 返回 x => x*n 的闭包
    pass
```

---

## 5. `05_oop.py` — 类、继承、多态、魔术方法

```python
"""OOP。语法和 TS class 很像，重点是魔术方法（dunder）和 super()。"""
from dataclasses import dataclass

class Animal:
    kind = "animal"                       # 类属性，所有实例共享

    def __init__(self, name: str):
        self.name = name                  # 实例属性，不需要提前声明
        self._secret = "内部"              # 单下划线 = 约定俗成私有
        self.__hidden = 42                 # 双下划线 = 名称改写 _Animal__hidden

    def speak(self) -> str:
        return "..."

    # 魔术方法：类比 toString / Symbol.iterator / 运算符重载
    def __str__(self):
        return f"<{self.kind} {self.name}>"

    def __repr__(self):                    # 调试友好表示
        return f"Animal(name={self.name!r})"

    def __eq__(self, other):
        return isinstance(other, Animal) and other.name == self.name

    def __len__(self):
        return len(self.name)

    def __call__(self):                    # 让实例可以像函数一样调用
        return f"{self.name} 被调用了"


class Dog(Animal):
    kind = "dog"

    def __init__(self, name, breed="中华田园犬"):
        super().__init__(name)             # 类比 super()
        self.breed = breed

    def speak(self) -> str:                # 重写 = 多态
        return "Woof!"


class Cat(Animal):
    kind = "cat"
    def speak(self) -> str:
        return "Meow~"


# 多态：鸭子类型，不看类型只看有没有方法（比 TS 的 interface 更宽松）
for a in [Dog("旺财"), Cat("咪咪")]:
    print(a.speak(), str(a), len(a))
print(Dog("旺财") == Dog("旺财"))   # True，走 __eq__
print(Dog("旺财")())                # 走 __call__

# dataclass：自动生成 __init__ / __repr__ / __eq__，类比 TS interface + 简写
@dataclass
class Message:
    role: str
    content: str
    tokens: int = 0

m = Message("user", "你好")
print(m)                            # Message(role='user', content='你好', tokens=0)

# 上下文管理器：支持 with，类比 try/finally 封装
class Timer:
    def __enter__(self):
        import time
        self.start = time.perf_counter()
        return self
    def __exit__(self, exc_type, exc, tb):
        import time
        print(f"耗时 {time.perf_counter() - self.start:.3f}s")
        return False     # 返回 False 表示不吞掉异常

if __name__ == "__main__":
    # 练习：
    # 1) 给 Animal 加 __lt__，让列表能直接 sort()
    # 2) 写一个 Stack 类，支持 push/pop/len/迭代
    # 3) 用 dataclass 建模一个 Article(title, tags: list[str], score: float=0)
    with Timer():
        sum(range(1000000))
```

---

## 6. `06_exceptions_files.py` — 异常、文件、JSON

```python
"""异常处理 + 文件/目录 + JSON。这是写工具脚本的主战场。"""
import json
from pathlib import Path

# ---------- 异常 ----------
class AppError(Exception):
    """自定义业务异常基类"""

class ValidationError(AppError):
    def __init__(self, field: str, msg: str):
        super().__init__(f"{field}: {msg}")
        self.field = field

def parse_age(raw: str) -> int:
    try:
        age = int(raw)
    except ValueError as e:                       # 类比 catch (e)
        raise ValidationError("age", "不是合法整数") from e   # 保留原始异常链
    else:
        return age                                # 没异常才执行
    finally:
        print("parse_age 结束")                    # 一定执行，类比 finally

try:
    parse_age("abc")
except ValidationError as e:
    print("捕获:", e, "| 字段:", e.field, "| 原因:", e.__cause__)

# 不要裸 except，也不要吞异常
try:
    1 / 0
except ZeroDivisionError:
    print("除零")

# ---------- 文件读写（pathlib 比 os.path 好用，类比 Node fs/promises） ----------
base = Path(__file__).parent / "_demo"
base.mkdir(exist_ok=True)                 # mkdir -p

txt = base / "note.txt"
txt.write_text("你好\n第二行\n", encoding="utf-8")
print(txt.read_text(encoding="utf-8"))

# 大文件按行读，不会一次性载入内存
with txt.open(encoding="utf-8") as f:
    for line in f:
        print("行:", line.rstrip())

# 遍历目录
for p in base.glob("*.txt"):
    print(p.name, p.stat().st_size, "bytes")

# ---------- JSON ----------
data = {"name": "张三", "tags": ["ai", "python"], "score": 9.5}
js = base / "data.json"

# ensure_ascii=False 才能输出中文，indent 美化
js.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
loaded = json.loads(js.read_text(encoding="utf-8"))
print(loaded["name"], loaded["tags"])

# 原子写入：先写临时文件再替换，防止写一半崩了把原文件弄坏
def atomic_write_json(path: Path, obj) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)

atomic_write_json(js, {**data, "score": 10})

# 清理
import shutil
shutil.rmtree(base, ignore_errors=True)

if __name__ == "__main__":
    # 练习：
    # 1) 批量读取目录下所有 .txt，拼成一个 merged.txt
    # 2) 读 JSON 失败时返回默认值 {}，并打印警告
    # 3) 把 CSV（用 csv 模块）转成 list[dict]
    pass
```

---

## 7. `07_regex_decorator_generator.py` — 正则 / 装饰器 / 生成器

```python
"""三件套。正则处理日志、装饰器写重试/计时、生成器处理大数据。"""
import re
import time
import functools
from typing import Iterator

# ---------- 正则 ----------
text = """
192.168.1.10 - - [10/Oct/2024:13:55:36 +0800] "GET /index.html HTTP/1.1" 200 1043
10.0.0.5 - - [10/Oct/2024:13:55:37 +0800] "POST /api/login HTTP/1.1" 404 512
192.168.1.10 - - [10/Oct/2024:13:55:38 +0800] "GET /missing HTTP/1.1" 404 231
"""

ip_re = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
print(ip_re.findall(text))                 # 类比 str.match(/.../g)

# 命名分组，读起来清楚
line_re = re.compile(
    r'(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+-\s+-\s+'
    r'\[(?P<time>[^\]]+)\]\s+'
    r'"(?P<method>[A-Z]+)\s+(?P<path>\S+)[^"]*"\s+'
    r'(?P<status>\d{3})\s+(?P<size>\d+)'
)

for m in line_re.finditer(text):           # finditer 比 findall 信息更全
    print(m.group("ip"), m.group("method"), m.group("path"), m.group("status"))

# 常用函数：search（第一个）、fullmatch、sub（替换）、split
print(re.sub(r"\s+", " ", "a   b    c"))
print(re.search(r"\d{3}", "code: 404").group())
print(re.fullmatch(r"\d{11}", "13800138000") is not None)

# ---------- 装饰器：类比高阶函数包装，但有 @ 语法糖 ----------
def timer(func):
    @functools.wraps(func)                 # 保留原函数名/文档
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"[timer] {func.__name__} {time.perf_counter()-start:.4f}s")
    return wrapper

def retry(times: int = 3, exceptions=(Exception,)):
    """带参数的装饰器：外面多包一层"""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions:
                    if i == times:
                        raise
                    print(f"[retry] 第 {i} 次失败，重试…")
        return wrapper
    return decorator

@timer
def slow_sum(n: int) -> int:
    return sum(range(n))

_attempt = 0
@retry(times=3)
def flaky():
    global _attempt
    _attempt += 1
    if _attempt < 3:
        raise RuntimeError("网络抖动")
    return "ok"

print(slow_sum(1_000_000))
print(flaky())

# ---------- 生成器：惰性求值，处理大文件/流式数据 ----------
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")        # 类比 function* + yield

def count_words(lines) -> Iterator[tuple[str, int]]:
    for line in lines:
        for word in line.split():
            yield word

# 惰性管道：不会把整个文件读进内存
print(sum(1 for _ in range(10)))           # 生成器表达式

# 无限序列 + 手动截断
def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

from itertools import islice
print(list(islice(fib(), 10)))

if __name__ == "__main__":
    # 练习：
    # 1) 写 @log_calls 装饰器，打印函数名和参数
    # 2) 写一个 @cache 装饰器（或用 functools.lru_cache）
    # 3) 用生成器实现「分批读取 10000 条数据，每 100 条 yield 一次」
    pass
```

---

## 8. `08_typing_pytest.py` — 类型注解 + 测试 + 调试

```python
"""类型注解（类比 TS）+ pytest。注解不会被运行时强制检查，但 IDE 会帮你。"""
from typing import Optional, Iterable, Callable
from dataclasses import dataclass

@dataclass
class Item:
    name: str
    price: float
    tags: list[str] = None

# 常见注解写法
def total_price(items: list[Item]) -> float:
    return sum(i.price for i in items)

def find_by_name(items: Iterable[Item], name: str) -> Optional[Item]:
    """3.10+ 可以写 Item | None"""
    return next((i for i in items if i.name == name), None)

def apply(items: list[Item], fn: Callable[[Item], bool]) -> list[Item]:
    return [i for i in items if fn(i)]

# 调试三板斧：
#   1) print / f-string 打点
#   2) breakpoint()   —— 等价 debugger，命令行里 c 继续、n 下一行、p expr 打印
#   3) python -m pdb script.py

if __name__ == "__main__":
    data = [Item("苹果", 5.0), Item("香蕉", 3.0)]
    print(total_price(data))
    print(find_by_name(data, "香蕉"))
    print(apply(data, lambda i: i.price > 4))
```

对应测试文件 `tests/test_book.py`（在实战 1 后面一起给）。

---

## 9. 实战 1：命令行通讯录

**需求**：增删改查 + JSON 持久化 + 异常保护。分三层：`storage`（IO）→ `book`（业务）→ `main`（CLI），这是为后面写 AI 工具链练分层思维。

### `contacts/__init__.py`

```python

```

### `contacts/storage.py`

```python
"""数据持久化层：只管读写 JSON，不掺业务逻辑。"""
import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).parent / "contacts.json"
Contacts = dict[str, dict[str, str]]


class StorageError(Exception):
    """存储层异常"""


def load_contacts(path: Path = DATA_FILE) -> Contacts:
    if not path.exists():
        return {}
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as e:
        raise StorageError(f"读取失败: {e}") from e

    if not raw.strip():
        return {}
    try:
        data: Any = json.loads(raw)
    except json.JSONDecodeError as e:
        raise StorageError(f"JSON 解析失败（第 {e.lineno} 行）: {e.msg}") from e

    if not isinstance(data, dict):
        raise StorageError("数据格式错误：根节点应为对象")
    for name, info in data.items():
        if not isinstance(info, dict) or "phone" not in info:
            raise StorageError(f"数据格式错误：联系人 {name} 字段缺失")
    return data


def save_contacts(contacts: Contacts, path: Path = DATA_FILE) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    try:
        tmp.write_text(
            json.dumps(contacts, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        tmp.replace(path)          # 原子替换，防止写坏原文件
    except OSError as e:
        tmp.unlink(missing_ok=True)
        raise StorageError(f"写入失败: {e}") from e
```

### `contacts/book.py`

```python
"""业务逻辑层：纯内存操作 + 校验，方便单元测试。"""
from typing import Iterator


class ContactError(Exception):
    """业务异常基类"""

class DuplicateContact(ContactError):
    pass

class ContactNotFound(ContactError):
    pass

class InvalidContact(ContactError):
    pass


class ContactBook:
    def __init__(self, contacts: dict[str, dict[str, str]] | None = None):
        self._contacts: dict[str, dict[str, str]] = dict(contacts or {})

    # ---- 内部校验 ----
    @staticmethod
    def _validate(name: str, phone: str) -> None:
        if not name or not name.strip():
            raise InvalidContact("姓名不能为空")
        if not phone or not phone.strip():
            raise InvalidContact("电话不能为空")
        if not all(c.isdigit() or c in "-+ " for c in phone):
            raise InvalidContact(f"电话格式不合法: {phone}")

    # ---- 增 ----
    def add(self, name: str, phone: str, email: str = "") -> dict[str, str]:
        name, phone = name.strip(), phone.strip()
        self._validate(name, phone)
        if name in self._contacts:
            raise DuplicateContact(f"联系人已存在: {name}")
        self._contacts[name] = {"phone": phone, "email": email.strip()}
        return self._contacts[name]

    # ---- 查 ----
    def get(self, name: str) -> dict[str, str]:
        try:
            return self._contacts[name]
        except KeyError:
            raise ContactNotFound(f"找不到联系人: {name}") from None

    def search(self, keyword: str) -> list[tuple[str, dict[str, str]]]:
        kw = keyword.lower()
        return [
            (n, i) for n, i in self._contacts.items()
            if kw in n.lower() or kw in i.get("phone", "") or kw in i.get("email", "").lower()
        ]

    def all(self) -> list[tuple[str, dict[str, str]]]:
        return sorted(self._contacts.items(), key=lambda kv: kv[0])

    # ---- 改 ----
    def update(self, name: str, **fields: str) -> dict[str, str]:
        current = self.get(name)          # 不存在会抛 ContactNotFound
        if "phone" in fields:
            self._validate(name, fields["phone"])
        merged = {**current, **{k: v for k, v in fields.items() if v is not None}}
        self._contacts[name] = merged
        return merged

    # ---- 删 ----
    def delete(self, name: str) -> None:
        if name not in self._contacts:
            raise ContactNotFound(f"找不到联系人: {name}")
        del self._contacts[name]

    # ---- 给存储层用 ----
    def export(self) -> dict[str, dict[str, str]]:
        return dict(self._contacts)

    def __len__(self) -> int:
        return len(self._contacts)

    def __iter__(self) -> Iterator[tuple[str, dict[str, str]]]:
        return iter(self.all())
```

### `contacts/main.py`

```python
"""CLI 入口：argparse 解析参数，所有异常在这里统一兜底。"""
import argparse
import sys

from contacts.book import ContactBook, ContactError
from contacts.storage import StorageError, load_contacts, save_contacts


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="contacts", description="命令行通讯录")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add", help="新增联系人")
    a.add_argument("name")
    a.add_argument("phone")
    a.add_argument("-e", "--email", default="")

    l = sub.add_parser("list", help="列出全部")
    l.add_argument("-k", "--keyword", default="", help="按关键字搜索")

    g = sub.add_parser("get", help="查看单个")
    g.add_argument("name")

    u = sub.add_parser("update", help="修改")
    u.add_argument("name")
    u.add_argument("-p", "--phone")
    u.add_argument("-e", "--email")

    d = sub.add_parser("delete", help="删除")
    d.add_argument("name")
    return p


def print_book(items) -> None:
    if not items:
        print("（空）")
        return
    width = max(len(n) for n, _ in items)
    for name, info in items:
        print(f"{name:<{width}}  {info['phone']:<15} {info.get('email', '')}")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        book = ContactBook(load_contacts())

        if args.command == "add":
            info = book.add(args.name, args.phone, args.email)
            print(f"✅ 已添加 {args.name}: {info['phone']}")
        elif args.command == "list":
            print_book(book.search(args.keyword) if args.keyword else book.all())
        elif args.command == "get":
            print_book([(args.name, book.get(args.name))])
        elif args.command == "update":
            book.update(args.name, phone=args.phone, email=args.email)
            print(f"✅ 已更新 {args.name}")
        elif args.command == "delete":
            book.delete(args.name)
            print(f"🗑️ 已删除 {args.name}")

        save_contacts(book.export())
        return 0

    except (ContactError, StorageError) as e:   # 预期内错误：友好提示
        print(f"❌ {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\n已取消", file=sys.stderr)
        return 130
    except Exception as e:                      # 兜底，别吞掉堆栈信息
        print(f"💥 未预期错误: {type(e).__name__}: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

运行：

```bash
python -m contacts.main add 张三 13800138000 -e zs@x.com
python -m contacts.main add 李四 13900139000
python -m contacts.main list
python -m contacts.main list -k 张
python -m contacts.main get 张三
python -m contacts.main update 张三 -p 13700137000
python -m contacts.main delete 李四
python -m contacts.main get 不存在      # 退出码 1，友好报错
```

### `tests/test_book.py`

```python
import pytest
from contacts.book import ContactBook, ContactNotFound, DuplicateContact, InvalidContact


@pytest.fixture
def book():
    return ContactBook({"张三": {"phone": "13800138000", "email": "zs@x.com"}})


def test_add_and_get(book):
    book.add("李四", "13900139000")
    assert book.get("李四")["phone"] == "13900139000"
    assert len(book) == 2


def test_duplicate_raises(book):
    with pytest.raises(DuplicateContact):
        book.add("张三", "1")


@pytest.mark.parametrize("name,phone", [("", "1"), ("a", ""), ("a", "abc")])
def test_invalid_raises(book, name, phone):
    with pytest.raises(InvalidContact):
        book.add(name, phone)


def test_not_found(book):
    with pytest.raises(ContactNotFound):
        book.get("不存在")


def test_search(book):
    assert len(book.search("张")) == 1
    assert len(book.search("138")) == 1
    assert len(book.search("zzz")) == 0
```

```bash
pytest -q
```

---

## 10. 实战 2：日志正则分析

### `logs/access.log`（自己造几行）

```
192.168.1.10 - - [10/Oct/2024:13:55:36 +0800] "GET /index.html HTTP/1.1" 200 1043
10.0.0.5 - - [10/Oct/2024:13:55:37 +0800] "POST /api/login HTTP/1.1" 404 512
192.168.1.10 - - [10/Oct/2024:13:55:38 +0800] "GET /missing HTTP/1.1" 404 231
172.16.0.8 - - [10/Oct/2024:13:55:39 +0800] "GET /api/user HTTP/1.1" 500 87
10.0.0.5 - - [10/Oct/2024:13:55:40 +0800] "GET /static/app.js HTTP/1.1" 200 88213
192.168.1.10 - - [10/Oct/2024:13:55:41 +0800] "GET /nope HTTP/1.1" 404 12
172.16.0.8 - - [10/Oct/2024:13:55:42 +0800] "GET /health HTTP/1.1" 200 3
```

### `log_analyzer.py`

```python
"""从 nginx 风格日志里提取 IP / 状态码，统计 404。"""
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, asdict
from pathlib import Path

LOG_PATTERN = re.compile(
    r'(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+-\s+-\s+'
    r'\[(?P<time>[^\]]+)\]\s+'
    r'"(?P<method>[A-Z]+)\s+(?P<path>\S+)[^"]*"\s+'
    r'(?P<status>\d{3})\s+(?P<size>\d+)'
)


@dataclass
class LogEntry:
    ip: str
    time: str
    method: str
    path: str
    status: int
    size: int


def parse_line(line: str) -> LogEntry | None:
    m = LOG_PATTERN.search(line)
    if not m:
        return None
    return LogEntry(
        ip=m["ip"],
        time=m["time"],
        method=m["method"],
        path=m["path"],
        status=int(m["status"]),
        size=int(m["size"]),
    )


def iter_entries(path: Path):
    """生成器：逐行解析，大日志也不吃内存。"""
    with path.open(encoding="utf-8", errors="ignore") as f:
        for lineno, line in enumerate(f, 1):
            entry = parse_line(line)
            if entry is None:
                print(f"⚠️ 第 {lineno} 行无法解析，已跳过", file=sys.stderr)
                continue
            yield entry


def analyze(path: Path) -> dict:
    entries = list(iter_entries(path))
    status_counter = Counter(e.status for e in entries)
    ip_counter = Counter(e.ip for e in entries)
    not_found = [e for e in entries if e.status == 404]

    return {
        "file": str(path),
        "total_lines": len(entries),
        "status_distribution": dict(status_counter.most_common()),
        "404_count": len(not_found),
        "404_top_paths": dict(Counter(e.path for e in not_found).most_common(5)),
        "top_ips": dict(ip_counter.most_common(5)),
    }


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("logs/access.log")
    if not path.exists():
        print(f"❌ 文件不存在: {path}", file=sys.stderr)
        return 1

    report = analyze(path)
    print(json.dumps(report, ensure_ascii=False, indent=2))

    out = path.with_name("report.json")
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n✅ 报告已写入 {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

```bash
python log_analyzer.py logs/access.log
```

---

## 11. 学习节奏建议

| 天  | 内容            | 验收                                            |
| --- | --------------- | ----------------------------------------------- |
| 1   | `01`~`03`       | 能把 JS 的 `map/filter/reduce` 全用推导式写一遍 |
| 2   | `04`~`05`       | 能用 class 重写一个前端写过的组件数据结构       |
| 3   | `06`            | 能读目录、写 JSON、所有 IO 都包 try/except      |
| 4   | `07`            | 手写 `@timer` `@retry`，正则能抠出日志字段      |
| 5~6 | 实战 1 + pytest | `pytest -q` 全绿                                |
| 7   | 实战 2          | 换成自己的真实日志跑通                          |

**通关自测（对应你的标准）**

- [ ] 能不看答案，从零写出通讯录的 `add/get/update/delete` 并持久化
- [ ] 能解释 `list.copy()` 和 `deepcopy` 的区别，并说出前端里对应什么
- [ ] 能读懂一个 200 行脚本：知道每层在干什么、异常从哪抛到哪
- [ ] `python -m venv` → `pip install` → `pip freeze` 一套不查文档

要不要我再补一份 **「知识点 → 对应练习题」的题库文件**（每个知识点 3~5 题、带参考答案和 pytest 用例）？这样你可以边学边自测。
