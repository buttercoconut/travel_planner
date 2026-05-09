# models/travel_product.py
from pydantic import BaseModel
from typing import Dict, List

class TravelProductBase(BaseModel):
    name: str
    description: str
    price: float
    details: Dict

class TravelProductCreate(TravelProductBase):
    pass

class TravelProduct(TravelProductBase):
    id: int
    class Config:
        orm_mode = True
