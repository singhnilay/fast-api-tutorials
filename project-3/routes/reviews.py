from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select, func
from models import Review, ReadReview, ReviewCreate, ReviewUpdate
from database import get_session

router = APIRouter(prefix = "/reviews", tags=["reviews"])

@router.post("/create", response_model=ReadReview)
def create_review(review: ReviewCreate, session: Session = Depends(get_session)):
    existing = session.exec(
        select(Review).where(
            Review.playName == review.playName,
            Review.reviewerName == review.reviewerName
        )
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Review already exists for this play and reviewer")
    
    db_review = Review(**review.model_dump())
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    
    return ReadReview(
        id=db_review.id,
        playName=db_review.playName,
        reviewerName=db_review.reviewerName,
        rating=db_review.rating,
        comment=db_review.comment,
        createdAt=db_review.createdAt
    )


@router.post("/list", response_model=list[ReadReview])
def list_reviews(
    play_name : str | None = Query(None, description="Filter by play name"),
    skip : int = Query(0, ge=0, description="Number of reviews to skip"),
    limit : int = Query(10, ge=1, le=50, description="Max reviews to return"),
    session: Session = Depends(get_session)
    ):

    query = select(Review)

    if play_name:
        query = query.where(Review.playName == play_name)

    query = query.offset(skip).limit(limit)
    reviews = session.exec(query).all()
    return reviews


@router.get("/average/{playName}")
def getAvgRating(playName: str, session: Session = Depends(get_session)):
    result = session.exec(
        select(func.avg(Review.rating), func.count(Review.id)).where(
            Review.playName == playName
        )
    ).first()

    avg, count = result

    if count == 0:
        raise HTTPException(status_code=404, detail=f"No review found for {playName}")

    return {
        "playName" : playName,
        "average" : round(avg, 2),
        "count" : count
    }


@router.get("/review/{id}")
def getReviewById(id : int, session: Session = Depends(get_session), response_model = ReadReview):
    review = session.get(Review, id)
    if not review:
        raise HTTPException(status_code = 404, details = f"No review found with the id. : {id}")
    return review

@router.patch("/update/{id}", response_model=ReviewUpdate)
def updateReviewById(id : int, reviewUpdate : ReviewUpdate, session: Session = Depends(get_session)):
    review = session.get(Review, id)

    if not review:
        raise HTTPException(status_code=404, detail = f"Review with review id : {id}, not found")

    update_data = reviewUpdate.model_dump(exclude_unset = True)

    for key, value in update_data.items():
        setattr(review, key, value)

    session.add(review)
    session.commit()
    session.refresh(review)
    return ReadReview(
        id=review.id,
        playName=review.playName,
        reviewerName=review.reviewerName,
        rating=review.rating,
        comment=review.comment,
        createdAt=review.createdAt
    )


@router.delete("/delete/{id}")
def deleteReviewById(id : int, session: Session = Depends(get_session)):
    review = session.get(Review, id)
    if not review:
        raise HTTPException(status_code = 404, detail= f"Review with id : {id} not found")

    session.delete(review)
    session.commit()

    return {
        "message" : "Review deleted successfully",
        "status" : "success"
    }

