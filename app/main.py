from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from . import models
from .database import engine, get_db
from .routes import auth, users
from .websockets import chat
from contextlib import asynccontextmanager
from .utils.admin_setup import create_admin_user


@asynccontextmanager
async def lifespan(app: FastAPI):
    db_gen = get_db()
    db = next(db_gen)
    try:
        create_admin_user(db)
        yield
    finally:
        db_gen.close()


models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Chat Application",
    lifespan=lifespan
)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(chat.router)


@app.get("/")
def home():
    return RedirectResponse('/docs')

