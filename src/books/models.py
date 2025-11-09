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
