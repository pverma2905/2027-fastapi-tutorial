from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.routers import product,category
from app.core.config import settings

app = FastAPI(title=settings.app_name)


@app.get("/")
def home():
    return {"message":"Hello World"}

app.include_router(product.router, prefix=settings.api_prefix)
app.include_router(category.router, prefix=settings.api_prefix)