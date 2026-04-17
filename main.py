from fastapi import FastAPI
from api.v1.routes import products
from api.v1.core.db import engine, Base
from api.v1.models.models import Product
from api.v1.models import models

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, Product Management!"}

app.include_router(products.router, prefix="/api/v1")
