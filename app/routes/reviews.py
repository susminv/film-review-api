from fastapi import APIRouter, Depends, FastAPI, File, Request, UploadFile
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from sqlalchemy.orm import Session

import app
from app.database import get_db
from app import crud, services
from app.schemas import (
    PostReviewResponse,
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)

#------------------------------------------Handle pydantic validation errors------------------------------------------#
fastapp = FastAPI()
@fastapp.exception_handler(ValidationError)
async def validation_exception_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=400,
        content={"detail": exc.errors()}
    )

#------------------------------------------GET operations for film reviews------------------------------------------#
# GET : All reviews
@router.get("/get-film-reviews", response_model=list[ReviewResponse])
def get_all_reviews(db: Session = Depends(get_db), page: int = 1, page_size: int = 10):
    return crud.get_all_reviews(db, page, page_size)

# GET : All reviews for a specific film
@router.get("/get-film-reviews/{film_id}", response_model=list[ReviewResponse])
def get_film_specific_reviews(film_id: int, db: Session = Depends(get_db), page: int = 1, page_size: int = 10):
    return crud.get_film_specific_reviews(db, film_id, page, page_size)

# GET : All reviews by a specific customer
@router.get("/get-customer-reviews/{customer_id}", response_model=list[ReviewResponse])
def get_customer_specific_reviews(customer_id: int, db: Session = Depends(get_db), page: int = 1, page_size: int = 10):
    return crud.get_customer_specific_reviews(db, customer_id, page, page_size)

# GET : Get a specific review by its ID
@router.get("/get-review/{review_id}", response_model=ReviewResponse)
def get_review_by_id(review_id: int, db: Session = Depends(get_db)):
    return crud.get_review_by_id(db, review_id)

#------------------------------------------POST operations for film reviews------------------------------------------#
# POST : Create a new review
@router.post("/create-review", response_model=PostReviewResponse)
def create_review(review: ReviewCreate, db: Session = Depends(get_db)):
    return crud.create_review(db, review)

#------------------------------------------PUT operations for film reviews------------------------------------------#
# PUT : Update an existing review by ID
@router.put("/update-review/{review_id}", response_model=PostReviewResponse)
def update_review(review_id: int, review: ReviewUpdate, db: Session = Depends(get_db)):
    return crud.update_review(db, review_id, review)

#------------------------------------------DELETE operations for film reviews------------------------------------------#
#DELETE : Delete a review by ID
@router.delete("/delete-review/{review_id}")
def delete_review(review_id: int, db: Session = Depends(get_db)):
    return crud.delete_review(db, review_id)


#------------------------------------------File Upload for film reviews------------------------------------------#
@router.post("/upload-photo/{review_id}")
async def upload_image(review_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    return await services.upload_image(db, review_id, file)


#------------------------------------------File Download for film reviews------------------------------------------#
@router.get("/download-photo/{review_id}")
def download_image(review_id: int,db: Session = Depends(get_db)):
    return services.download_image(db, review_id)

#------------------------------------------Download csv of all reviews------------------------------------------#
@router.get("/download-csv")
def download_csv(db: Session = Depends(get_db)):
    return services.download_csv(db)