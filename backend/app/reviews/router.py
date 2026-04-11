from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.reviews.schemas import ReviewCreate, ReviewOut, ReviewUpdate
from app.reviews.service import ReviewService
from app.users.models import User

router = APIRouter(tags=['Reviews'])


@router.post('/reviews', response_model=ReviewOut)
def create_review(payload: ReviewCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> ReviewOut:
    return ReviewOut.model_validate(ReviewService(db).create(user, payload))


@router.get('/tours/{tour_id}/reviews', response_model=list[ReviewOut])
def list_reviews(tour_id: int, db: Session = Depends(get_db)) -> list[ReviewOut]:
    reviews = ReviewService(db).repo.list_by_tour(tour_id)
    return [ReviewOut.model_validate(r) for r in reviews]


@router.patch('/reviews/{review_id}', response_model=ReviewOut)
def update_review(
    review_id: int,
    payload: ReviewUpdate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ReviewOut:
    return ReviewOut.model_validate(ReviewService(db).update(user, review_id, payload))


@router.delete('/reviews/{review_id}')
def delete_review(review_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> dict:
    ReviewService(db).delete(user, review_id)
    return {'message': 'Deleted'}
