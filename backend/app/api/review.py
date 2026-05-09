# api/review.py
from fastapi import APIRouter, HTTPException
from ..services.review_service import create_review, get_review, list_reviews
from ..models.review import ReviewCreate, Review

router = APIRouter()

@router.post("/", response_model=Review)
async def create_review_endpoint(review_in: ReviewCreate):
    return await create_review(review_in)

@router.get("/{review_id}", response_model=Review)
async def read_review(review_id: int):
    try:
        return await get_review(review_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Review not found")

@router.get("/", response_model=list[Review])
async def read_reviews():
    return await list_reviews()
