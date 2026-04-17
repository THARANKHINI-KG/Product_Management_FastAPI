from sqlalchemy.orm import Session
from api.v1.models.models import Product
from api.v1.schemas.schemas import ProductCreate, ProductUpdate

def create_product(db: Session, product: ProductCreate):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_products(db: Session):
    return db.query(Product).filter(Product.is_active==True).all()

def get_product(db: Session, product_id: int):
     return db.query(Product).filter(
        Product.id == product_id,
        Product.is_active==True
    ).first()

def update_product(db:Session, product_id:int, update_data:ProductUpdate):
    # Fetch only active products
    product = db.query(Product).filter(
        Product.id == product_id,
        Product.is_active == True
    ).first()
    
    if product:
        # Update only the fields provided
        data = update_data.dict(exclude_unset=True)
        for key, value in data.items():
            setattr(product, key, value)
        db.commit()
        db.refresh(product)
    return product

def delete_product(db: Session, product_id: int):
    product = get_product(db, product_id)
    if product and product.is_active:
        product.is_active = False
        db.commit()
        db.refresh(product)
    return product