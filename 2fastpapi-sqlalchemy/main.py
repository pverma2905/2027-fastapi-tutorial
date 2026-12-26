# from fastapi import FastAPI
# from app.database.session import Base, engine
# from app.routers import product
# from app.core.config import settings



# app = FastAPI()


# @app.get("/")
# async def root():
#     return {"message": "Hello World"}


# Base.metadata.create_all(bind=engine)
# app.include_router(product.router, prefix=settings.prefix, tags=["Products"])




from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.database.session import Base, engine
from app.models import product as _product_model  # noqa: F401
from app.routers import product


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.api_version,
    lifespan=lifespan,
)


app.include_router(product.router, prefix=settings.prefix)