from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import models, schemas
from ..services import travel_product_service
from ..config import DATABASE_URL
from ..database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.TravelProduct)
def create_product(product: schemas.TravelProductCreate, db: Session = Depends(get_db)):
    return travel_product_service.create_product(db, product)

@router.get("/", response_model=list[schemas.TravelProduct])
def read_products(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    products = travel_product_service.get_products(db, skip=skip, limit=limit)
    return products
