# main.py
from fastapi import FastAPI
from .api import user, travel_product, booking, review

app = FastAPI(title="Travel Planner API")

app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(travel_product.router, prefix="/products", tags=["products"])
app.include_router(booking.router, prefix="/bookings", tags=["bookings"])
app.include_router(review.router, prefix="/reviews", tags=["reviews"])

@app.get("/")
async def root():
    return {"message": "Welcome to Travel Planner API"}
