from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, timezone

class Review(SQLModel, table=True):
    id : Optional[int] = Field(default=None, primary_key=True)
    playName : str = Field(index = True)
    reviewerName : str
    rating : int = Field(ge=1, le=5)
    comment : str
    createdAt : datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ReviewCreate(SQLModel):
    playName : str 
    reviewerName :  str
    rating : int = Field(ge=1, le=5)
    comment : str


class ReadReview(SQLModel):
    id : int
    playName : str
    reviewerName : str
    rating : int
    comment : str
    createdAt : datetime


class ReviewUpdate(SQLModel):
    rating : Optional[int] = Field(default=None,ge=1, le=5)
    comment : Optional[str] = None


