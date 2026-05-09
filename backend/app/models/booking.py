# models/booking.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BookingBase(BaseModel):
    user_id: int
    product_id: int
    start_date: datetime
    end_date: datetime
    total_price: float

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: int
    status: str
    class Config:
        orm_mode = True
