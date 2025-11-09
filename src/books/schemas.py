from pydantic import BaseModel, Field
import uuid
from datetime import datetime


class Book(BaseModel):
    uid: uuid.UUID = Field(..., description="书籍id")
    title: str = Field(..., description="书籍标题")
    author: str = Field(..., description="书籍作者")
    publisher: str = Field(..., description="书籍出版者")
    page_count: int = Field(..., description="书籍页数")
    language: str = Field(..., description="书籍语言")
    created_at: datetime = Field(..., description="创建时间")
    update_at: datetime = Field(..., description="更新时间")


class BookCreateModel(BaseModel):
    title: str = Field(..., description="书籍标题")
    author: str = Field(..., description="书籍作者")
    publisher: str = Field(..., description="书籍出版者")
    page_count: int = Field(..., description="书籍页数")
    language: str = Field(..., description="书籍语言")


class BookUpdateModel(BaseModel):
    title: str = Field(..., description="书籍标题")
    author: str = Field(..., description="书籍作者")
    publisher: str = Field(..., description="书籍出版者")
    page_count: int = Field(..., description="书籍页数")
    language: str = Field(..., description="书籍语言")
