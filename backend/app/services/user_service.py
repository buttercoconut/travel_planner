from sqlalchemy.orm import Session
from .. import models, schemas
from ..config import SECRET_KEY, ALGORITHM
from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import jwt

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# User service

def get_users(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(email=user.email, full_name=user.full_name, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Travel product service

def get_products(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.TravelProduct).offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.TravelProductCreate):
    db_product = models.TravelProduct(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
