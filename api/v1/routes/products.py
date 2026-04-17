from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from api.v1.services.products_services import ProductService
from api.v1.core.db import get_db

router = APIRouter(prefix="/products", tags=["products"])

class ProductCreate(BaseModel):
    name: str
    description: str
    price: int

class ProductUpdate(BaseModel):
   name: str
   description: str
   price: int

# get all products
@router.get("/")
def get_products(db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.get_products()

# create product
@router.post("/")
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.create_product(product)

# get product by id
@router.get("/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.get_product_by_id(product_id)

# update product by id
@router.put("/{product_id}")
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.update_product(product_id, product)

# delete product by id
@router.delete("/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.delete_product_by_id(product_id)



########################
'''
# get all products
@router.get("/")
def get_products(product_service:ProductService = Depends(ProductService.get_product_service)):
    return product_service.get_products()

# create product
@router.post("/")
def create_product(product:ProductCreate, product_service:ProductService = Depends(ProductService.get_product_service)):
    return product_service.create_product(product)


# get product by id
# url: localhost:8000/api/v1/products/1 or /2 -- GET
@router.get("/{product_id}")
def get_product_by_id(product_id:int, product_service:ProductService = Depends(ProductService.get_product_service)):
    return product_service.get_product_by_id(product_id)

# update product by product id
# url: localhost:8000/api/v1/products/1 or /2 -- PUT
@router.put("/{product_id}")
def update_product_by_id(product_id:int, product:ProductUpdate, product_service:ProductService = Depends(ProductService.get_product_service)):
    return product_service.update_product_by_id(product_id, product)

# delete product by id
# url: localhost:8000/api/v1/products/1 or /2 -- DELETE
@router.delete("/{product_id}")
def delete_product_by_id(product_id:int, product_service:ProductService = Depends(ProductService.get_product_service)):
    return product_service.delete_product_by_id(product_id)

'''