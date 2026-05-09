# services/review_service.py
from typing import List
from ..models.review import Review, ReviewCreate

_reviews: List[Review] = []
_next_id = 1

async def create_review(review_in: ReviewCreate) -> Review:
    global _next_id
    review = Review(id=_next_id, **review_in.dict())
    _next_id += 1
    _reviews.append(review)
    return review

async def get_review(review_id: int) -> Review:
    for review in _reviews:
        if review.id == review_id:
            return review
    raise ValueError("Review not found")

async def list_reviews() -> List[Review]:
    return _reviews
