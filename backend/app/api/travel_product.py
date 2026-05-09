# api/travel_product.py
from fastapi import APIRouter, HTTPException
from ..services.travel_product_service import create_product, get_product, list_products
from ..models.travel_product import TravelProductCreate, TravelProduct

router = APIRouter()

@router.post("/", response_model=TravelProduct)
async def create_travel_product(product_in: TravelProductCreate):
    return await create_product(product_in)

@router.get("/{product_id}", response_model=TravelProduct)
async def read_travel_product(product_id: int):
    try:
        return await get_product(product_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Product not found")

@router.get("/", response_model=list[TravelProduct])
async def read_travel_products():
    return await list_products()
