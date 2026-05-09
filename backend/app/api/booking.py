# api/booking.py
from fastapi import APIRouter, HTTPException
from ..services.booking_service import create_booking, get_booking, list_bookings
from ..models.booking import BookingCreate, Booking

router = APIRouter()

@router.post("/", response_model=Booking)
async def create_booking_endpoint(booking_in: BookingCreate):
    return await create_booking(booking_in)

@router.get("/{booking_id}", response_model=Booking)
async def read_booking(booking_id: int):
    try:
        return await get_booking(booking_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Booking not found")

@router.get("/", response_model=list[Booking])
async def read_bookings():
    return await list_bookings()
