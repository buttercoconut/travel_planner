from sqlalchemy.orm import Session
from .. import models, schemas

def get_products(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.TravelProduct).offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.TravelProductCreate):
    db_product = models.TravelProduct(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
