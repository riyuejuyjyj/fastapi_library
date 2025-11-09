from fastapi import APIRouter, Depends, status, Path, Body
from fastapi.exceptions import HTTPException
from typing import List
from .schemas import Book, BookCreateModel, BookUpdateModel

from .service import BookService
from src.db.main import get_session
from sqlmodel.ext.asyncio.session import AsyncSession

book_router = APIRouter(tags=["书籍管理"])
book_service = BookService()


@book_router.get(
    "/",
    summary="获取所有数据",
    response_model=List[Book],
    status_code=status.HTTP_200_OK,
)
async def get_all_books(session: AsyncSession = Depends(get_session)):
    books = await book_service.get_all_books(session)

    return books


@book_router.post(
    "/",
    summary="创造一本书",
    response_model=Book,
    status_code=status.HTTP_201_CREATED,
)
async def create_a_book(
    book_data: BookCreateModel = Body(..., description="书籍信息"),
    session: AsyncSession = Depends(get_session),
):
    new_book = await book_service.create_book(book_data, session)

    return new_book


@book_router.get(
    "/{book_uid}",
    summary="获取一本书",
    response_model=Book,
    status_code=status.HTTP_200_OK,
)
async def get_a_book(
    book_uid: str = Path(..., description="书籍id"),
    session: AsyncSession = Depends(get_session),
):
    book = await book_service.get_one_book(book_uid, session)

    if book:
        return book
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Book not found"
        )


@book_router.patch("/{book_uid}", summary="更新一本书")
async def update_a_book(
    book_uid: str = Path(..., description="书籍id"),
    book_update_data: BookUpdateModel = Body(default=..., description="书籍更新数据"),
    session: AsyncSession = Depends(get_session),
):
    update_book = await book_service.update_book(book_uid, book_update_data, session)

    if update_book:
        return update_book

    else:
        HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="book not found")


@book_router.delete(
    "/{book_uid}",
    summary="删除一本书",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_a_book(
    book_uid: str = Path(..., description="书籍id"),
    session: AsyncSession = Depends(get_session),
):
    delete_book = await book_service.delete_book(book_uid, session)

    if delete_book:
        return delete_book
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="book not found"
        )
