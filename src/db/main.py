# 导入 SQLModel 的 create_engine 函数和 text 对象，用于创建引擎和构建 SQL 语句
from sqlmodel import create_engine, text, SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker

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
        from src.auth.models import User

        # 使用连接同步运行数据库表创建操作
        # SQLModel.metadata.create_all 会根据模型定义创建所有表
        await conn.run_sync(SQLModel.metadata.create_all)


async def get_session() -> AsyncSession:  # type: ignore
    Session = sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)  # type: ignore

    async with Session() as session:  # type: ignore
        yield session  # type: ignore
