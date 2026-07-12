from fastapi import FastAPI

from database import Base, engine
from models import Product
from routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Management API",
    version="1.0.0"
)

app.include_router(router)