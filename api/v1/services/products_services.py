from sqlalchemy.orm import Session
from api.v1.core import crud
from api.v1.schemas.schemas import ProductCreate, ProductUpdate

class ProductService:

    def __init__(self, db: Session):
        self.db = db

    def get_products(self):
        return crud.get_products(self.db)

    def create_product(self, product: ProductCreate):
        return crud.create_product(self.db, product)

    def get_product_by_id(self, product_id: int):
        return crud.get_product(self.db, product_id)

    def update_product(self, product_id: int, product: ProductUpdate):
        return crud.update_product(self.db, product_id, product)

    def delete_product_by_id(self, product_id: int):
        return crud.delete_product(self.db, product_id)

    @staticmethod
    def get_product_service(db: Session):
        return ProductService(db)