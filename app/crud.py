from sqlalchemy.orm import Session
from .schemas import ReviewCreate, ReviewUpdate
from .models import FilmReviews, Film, Customer, Language
from .exceptions import ReviewNotFoundException, FilmNotFoundException, CustomerNotFoundException
from .utils import validate_review_exists, validate_film_exists, validate_customer_exists, format_get_responses
from fastapi import HTTPException
from .logger import logger


#------------------------------------------GET operations for film reviews------------------------------------------#

#GET : All reviews
def get_all_reviews(db: Session, page: int = 1, page_size: int = 10):
    try:
        logger.info(f"Fetching all reviews - Page: {page}, Page Size: {page_size}")
        offset = (page - 1) * page_size
        reviews = (db.query(
            FilmReviews,
            Film.title.label("film_title"),
            Film.release_year,
            Language.name.label("language"),
            Customer.first_name.label("customer_first_name"),
            Customer.last_name.label("customer_last_name")
            )
        .join(Film, FilmReviews.film_id == Film.film_id)
        .join(Language, Film.language_id == Language.language_id)
        .join(Customer, FilmReviews.customer_id == Customer.customer_id)
        .offset(offset)
        .limit(page_size)
        .all()
        )
        logger.info(f"Fetched {len(reviews)} reviews for page {page}")
        return format_get_responses(reviews)
    except Exception as e:
        logger.exception(f"Error fetching all reviews for page={page}, page_size={page_size}: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# GET : All reviews for a specific film
def get_film_specific_reviews(db: Session, film_id: int, page: int = 1, page_size: int = 10):
    try:
        validate_film_exists(db, film_id)
        logger.info(f"Fetching reviews for film ID: {film_id} - Page: {page}, Page Size: {page_size}")
        offset = (page - 1) * page_size
        reviews = (db.query(
            FilmReviews,
            Film.title.label("film_title"),
            Film.release_year,
            Language.name.label("language"),
            Customer.first_name.label("customer_first_name"),
            Customer.last_name.label("customer_last_name")
            )
        .join(Film, FilmReviews.film_id == Film.film_id)
        .join(Language, Film.language_id == Language.language_id)
        .join(Customer, FilmReviews.customer_id == Customer.customer_id)
        .filter(FilmReviews.film_id == film_id)
        .offset(offset)
        .limit(page_size)
        .all()
        )
        logger.info(f"Fetched {len(reviews)} reviews for film_id={film_id} on page {page}")
        return format_get_responses(reviews)
    except FilmNotFoundException as e:
        logger.warning(f"Film not found while fetching reviews: film_id={film_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.exception(f"Error fetching film-specific reviews for film_id={film_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# GET : All reviews by a specific customer
def get_customer_specific_reviews(db: Session, customer_id: int, page: int = 1, page_size: int = 10):
    try:
        validate_customer_exists(db, customer_id)
        logger.info(f"Fetching reviews for customer ID: {customer_id} - Page: {page}, Page Size: {page_size}")
        offset = (page - 1) * page_size
        reviews = (db.query(
            FilmReviews,
            Film.title.label("film_title"),
            Film.release_year,
            Language.name.label("language"),
            Customer.first_name.label("customer_first_name"),
            Customer.last_name.label("customer_last_name")
            )
        .join(Film, FilmReviews.film_id == Film.film_id)
        .join(Language, Film.language_id == Language.language_id)
        .join(Customer, FilmReviews.customer_id == Customer.customer_id)
        .filter(FilmReviews.customer_id == customer_id)
        .offset(offset)
        .limit(page_size)
        .all()
        )
        logger.info(f"Fetched {len(reviews)} reviews for customer_id={customer_id} on page {page}")
        return format_get_responses(reviews)
    except CustomerNotFoundException as e:
        logger.warning(f"Customer not found while fetching reviews: customer_id={customer_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.exception(f"Error fetching customer-specific reviews for customer_id={customer_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    
# GET : A single review by ID
def get_review_by_id(db: Session, review_id: int):
    try:
        logger.info(f"Fetching review by ID: review_id={review_id}")
        validate_review_exists(db, review_id)
        review = (db.query(
            FilmReviews,
            Film.title.label("film_title"),
            Film.release_year,
            Language.name.label("language"),
            Customer.first_name.label("customer_first_name"),
            Customer.last_name.label("customer_last_name")
            )
        .join(Film, FilmReviews.film_id == Film.film_id)
        .join(Language, Film.language_id == Language.language_id)
        .join(Customer, FilmReviews.customer_id == Customer.customer_id)
        .filter(FilmReviews.film_review_id == review_id)
        .first()
        )
        #Return the review
        logger.info(f"Fetched review successfully: review_id={review_id}")
        return format_get_responses([review])[0] if review else None
    except ReviewNotFoundException as e:
        logger.warning(f"Review not found while fetching by ID: review_id={review_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.exception(f"Error fetching review by ID review_id={review_id}: {e}")
        raise HTTPException(status_code=500, detail="What a pity")

#------------------------------------------POST operations for film reviews------------------------------------------#
#POST : Create a new review
def create_review(db: Session, review: ReviewCreate):
    try:
        logger.info(
            f"Creating review for film_id={review.film_id}, customer_id={review.customer_id}"
        )
        #Check if the film and customer exist before creating the review
        validate_film_exists(db, review.film_id)
        validate_customer_exists(db, review.customer_id)
        new_review = FilmReviews(
            film_id=review.film_id,
            customer_id=review.customer_id,
            review=review.review,
            rating=review.rating,
            attachment_filename=review.attachment_filename
        )
        db.add(new_review)
        db.commit()
        db.refresh(new_review)
        logger.info(f"Review created successfully: review_id={new_review.film_review_id}")
        return new_review
    except FilmNotFoundException as e:
        logger.warning(f"Film not found while creating review: film_id={review.film_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except CustomerNotFoundException as e:
        logger.warning(f"Customer not found while creating review: customer_id={review.customer_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.exception(
            f"Error creating review for film_id={review.film_id}, customer_id={review.customer_id}: {e}"
        )
        raise HTTPException(status_code=500, detail=str(e))
    


#------------------------------------------PUT operations for film reviews------------------------------------------#
#PUT : Update an existing review
def update_review(db: Session, review_id: int, review_update: ReviewUpdate):
    try:
        logger.info(
            f"Updating review_id={review_id} with film_id={review_update.film_id}, customer_id={review_update.customer_id}"
        )
        review = db.query(FilmReviews).filter(FilmReviews.film_review_id == review_id).first()
        #Check if the review exists, and if the new film_id and customer_id are valid before updating
        validate_review_exists(db, review_id)
        validate_film_exists(db, review_update.film_id)
        validate_customer_exists(db, review_update.customer_id)

        review.film_id = review_update.film_id
        review.customer_id = review_update.customer_id
        review.review = review_update.review
        review.rating = review_update.rating
        review.attachment_filename = review_update.attachment_filename
        db.commit()
        db.refresh(review)
        logger.info(f"Review updated successfully: review_id={review_id}")
        return review
    except ReviewNotFoundException as e:
        logger.warning(f"Review not found while updating: review_id={review_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except FilmNotFoundException as e:
        logger.warning(f"Film not found while updating review_id={review_id}: film_id={review_update.film_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except CustomerNotFoundException as e:
        logger.warning(
            f"Customer not found while updating review_id={review_id}: customer_id={review_update.customer_id}"
        )
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.exception(f"Error updating review_id={review_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))

#------------------------------------------DELETE operations for film reviews------------------------------------------#
#DELETE : Delete a review by ID
def delete_review(db: Session, review_id: int):
    try:
        logger.info(f"Deleting review: review_id={review_id}")
        validate_review_exists(db, review_id)
        review = db.query(FilmReviews).filter(FilmReviews.film_review_id == review_id).first()
        db.delete(review)
        db.commit()
        logger.info(f"Review deleted successfully: review_id={review_id}")
        return {"detail": f"Review with ID {review_id} deleted successfully"}
    except ReviewNotFoundException as e:
        logger.warning(f"Review not found while deleting: review_id={review_id}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.exception(f"Error deleting review_id={review_id}: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    