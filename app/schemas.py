from datetime import datetime
from pydantic import BaseModel, Field,field_validator


class ReviewBase(BaseModel):
    film_id: int
    customer_id: int

    review: str | None = Field(
        default=None,
        max_length=1000
    )

    rating: float | None = Field(
        default=None,
        ge=0,
        le=5
    )

    attachment_filename: str | None

    @field_validator("rating")
    @classmethod
    def validate_rating(cls, value):
        if value is not None and (value * 10) % 5 != 0:
            raise ValueError(
                "Rating must be in 0.5 increments"
            )
        return value


class ReviewCreate(ReviewBase):
    pass


class ReviewUpdate(ReviewBase):
    pass

class PostReviewResponse(ReviewBase):
    film_review_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }

class ReviewResponse(ReviewBase):
    film_review_id: int
    film_id: int
    customer_id: int
    customer_first_name: str
    customer_last_name: str
    film_title: str
    attachment_filename: str | None = None
    created_at: datetime
    updated_at: datetime
    release_year: int
    language: str

    @field_validator("release_year")
    @classmethod
    def validate_release_year(cls,value):
        current_year = int(datetime.now().year)
        if value < 1888 or value > current_year:
            raise ValueError(f"Release year must be between 1888 and {current_year}")
        return value
    model_config = {
        "from_attributes": True
    }