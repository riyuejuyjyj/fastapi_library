from fastapi import FastAPI
from .books.routes import book_router
from .auth.routes import auth_router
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
app.include_router(router=auth_router, prefix=f"/api/{version}/auth")
