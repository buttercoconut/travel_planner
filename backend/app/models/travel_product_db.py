from sqlalchemy import Column, Integer, String, Float, JSON
from ..database import Base

class TravelProduct(Base):
    __tablename__ = "travel_products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    tags = Column(JSON, default=[])
    details = Column(JSON, default={})
