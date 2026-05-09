# services/booking_service.py
from typing import List
from ..models.booking import Booking, BookingCreate

_bookings: List[Booking] = []
_next_id = 1

async def create_booking(booking_in: BookingCreate) -> Booking:
    global _next_id
    booking = Booking(id=_next_id, status="confirmed", **booking_in.dict())
    _next_id += 1
    _bookings.append(booking)
    return booking

async def get_booking(booking_id: int) -> Booking:
    for booking in _bookings:
        if booking.id == booking_id:
            return booking
    raise ValueError("Booking not found")

async def list_bookings() -> List[Booking]:
    return _bookings
