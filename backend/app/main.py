from fastapi import FastAPI
from .api import user, travel_product

app = FastAPI(title="Travel Planner API")

app.include_router(user.router, prefix="/users", tags=["users"])
app.include_router(travel_product.router, prefix="/products", tags=["products"])

@app.get("/")
async def root():
    return {"message": "Welcome to Travel Planner API"}
