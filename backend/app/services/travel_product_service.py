# services/travel_product_service.py
from typing import List
from ..models.travel_product import TravelProduct, TravelProductCreate

_products: List[TravelProduct] = []
_next_id = 1

async def create_product(product_in: TravelProductCreate) -> TravelProduct:
    global _next_id
    product = TravelProduct(id=_next_id, **product_in.dict())
    _next_id += 1
    _products.append(product)
    return product

async def get_product(product_id: int) -> TravelProduct:
    for product in _products:
        if product.id == product_id:
            return product
    raise ValueError("Product not found")

async def list_products() -> List[TravelProduct]:
    return _products
