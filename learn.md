# fastapi基本操作

## chapter1 fastapi创建数据库

### 1.在根目录下创建.env

```.env
DATABASE_URL = postgresql+asyncpg://root:Aa4115252397@111.115.201.206:5432/bookly
```

> 需要uv add pedantic-settings sqlmodel greenlet asyncpg

### 2.创建config.py

在src/config.py

```python
# 导入 pydantic-settings 中的基础设置类和配置字典
from pydantic_settings import BaseSettings, SettingsConfigDict


# 定义配置类，继承自 BaseSettings 以获得环境变量自动加载功能
class Settings(BaseSettings):
    # 声明 DATABASE_URL 配置项，类型为字符串
    # Pydantic 会自动从环境变量中读取同名变量赋值
    DATABASE_URL: str

    # 配置模型设置
    model_config = SettingsConfigDict(
        env_file=".env",    # 指定环境变量文件为 .env
        extra="ignore"      # 忽略未在模型中定义的额外环境变量
    )


# 创建 Settings 类的实例，用于全局配置访问
# type: ignore 注释告诉类型检查器忽略此行的类型检查
Config = Settings()  # type: ignore
```

### 3.创建db包

在src/db下创建__init__.py,main.py

```python
# 导入 SQLModel 的 create_engine 函数和 text 对象，用于创建引擎和构建 SQL 语句
from sqlmodel import create_engine, text

# 导入 SQLAlchemy 的异步引擎类，用于支持异步数据库操作
from sqlalchemy.ext.asyncio import AsyncEngine

# 从配置模块导入配置类，包含数据库连接信息
from src.config import Config

# 创建一个异步数据库引擎实例
# 使用 Config 类中的 DATABASE_URL 作为数据库连接字符串
# echo=True 参数会将所有 SQL 语句输出到控制台，便于调试
engine = AsyncEngine(create_engine(url=Config.DATABASE_URL, echo=True))


# 定义一个异步函数用于初始化数据库连接测试
async def init_db():
    # 使用异步上下文管理器启动数据库连接事务
    async with engine.begin() as conn:
        # 创建一个简单的 SQL 查询语句，用于测试数据库连接
        statement = text("SELECT 'hello' ;")

        # 执行 SQL 语句并获取结果
        result = await conn.execute(statement)

        # 打印查询结果的所有数据
        print(result.all())
```

### 4.创建生命周期

在src/__init__中添加一下代码

```python
from contextlib import asynccontextmanager
from src.db.main import init_db
@asasynccontextmanager
async def life_span(app: FastApi):
  print("server is starting")
  await init_db()
  yield
  print("server has been stopped")
  
```

然后将life_span绑定到app上

完整代码如下

```python
from fastapi import FastAPI
from .books.routes import book_router
from contextlib import asynccontextmanager
from src.db.main import init_db


@asynccontextmanager
async def life_span(app: FastAPI):
    print(f"server is starting ....")
    await init_db()
    yield
    print(f"server has been stopped")


version = "v1"

app = FastAPI(
    version=version, title="Bookly", description="A Rest API", lifespan=life_span
)

app.include_router(book_router, prefix=f"/api/{version}/books")

```

### 5.在模块下创建model

在src/book/model.py

```python
# 导入 SQLModel 基类，用于定义数据库模型
from sqlmodel import SQLModel, Field, Column

# 导入 PostgreSQL 特定的数据类型
import sqlalchemy.dialects.postgresql as pg

# 导入 datetime 类，用于处理时间戳字段
from datetime import datetime

# 导入 UUID 模块，用于生成唯一标识符
import uuid


# 定义 Book 数据模型类，继承自 SQLModel
# table=True 参数表示该类对应数据库中的表
class Book(SQLModel, table=True):
    # 书籍唯一标识符，使用 UUID 类型
    uid: uuid.UUID = Field(
        # 配置数据库列的详细属性
        sa_column=Column(
            pg.UUID,  # 使用 PostgreSQL 的 UUID 数据类型
            nullable=False,  # 不允许为空
            primary_key=True,  # 设置为主键
            default=uuid.uuid4(),  # 默认值为自动生成的 UUID
        )
    )

    # 书籍标题，字符串类型
    title: str

    # 作者姓名，字符串类型
    author: str

    # 出版社名称，字符串类型
    publisher: str

    # 页数，整数类型
    page_count: int

    # 语言，字符串类型
    language: str

    # 创建时间戳，datetime 类型
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))

    # 更新时间戳，datetime 类型
    update_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))

    def __repr__(self) -> str:
        return f"<Book {self.title}>"

```

### 6.更新db包

在db/main.py中

```python
# 导入 SQLModel 的 create_engine 函数和 text 对象，用于创建引擎和构建 SQL 语句
from sqlmodel import create_engine, text, SQLModel

# 导入 SQLAlchemy 的异步引擎类，用于支持异步数据库操作
from sqlalchemy.ext.asyncio import AsyncEngine

# 从配置模块导入配置类，包含数据库连接信息
from src.config import Config


# 创建一个异步数据库引擎实例
# 使用 Config 类中的 DATABASE_URL 作为数据库连接字符串
# echo=True 参数会将所有 SQL 语句输出到控制台，便于调试
engine = AsyncEngine(create_engine(url=Config.DATABASE_URL, echo=True))


# 定义一个异步函数用于初始化数据库连接测试
async def init_db():
    # 使用异步上下文管理器启动数据库连接事务
    async with engine.begin() as conn:
        # 创建一个简单的 SQL 查询语句，用于测试数据库连接
        # statement = text("SELECT 'hello' ;")

        # 执行 SQL 语句并获取结果
        # result = await conn.execute(statement)

        # 打印查询结果的所有数据
        # print(result.all())
        
        # 从书籍模型模块导入 Book 类
        from src.books.models import Book

        # 使用连接同步运行数据库表创建操作
        # SQLModel.metadata.create_all 会根据模型定义创建所有表
        await conn.run_sync(SQLModel.metadata.create_all)
```

这样就创建成功了！

### 7.使用alembic实现方便的数据库连接

```she
uv add alembic
alembic --help
```

安装好以后

```she
alembic init -t async migrations
```

可以看到在当前目录下生产了一个migrations文件夹

进入migrations文件夹，在env.py中添加以下代码和一些修改·

```python
from src.auth.models import User
from src.books.models import Book
from sqlmodel import SQLModel
from src.config import Config

# 修改数据库连接为我们自己的连接
config.set_main_option("sqlalchemy.url", Config.DATABASE_URL)

# 修改metadata
target_metadata = SQLModel.metadata
```

其实这里倒入了我们的模型和一些依赖

然后再在命令行运行

```shell
alembic revision --autogenerate -m "init"
```

便可以看到在migrations/version下有生产一个python文件



接着

```she
alembic upgradec head
```

