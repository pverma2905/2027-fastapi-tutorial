from fastapi import FastAPI

from app.core.config import settings
from app.database.session import Base, engine
from app.models import user as _user_model  
from app.routers import auth


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    version=settings.api_version,
 
)

app.include_router(auth.router, prefix=settings.prefix)