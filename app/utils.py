from click import Tuple
from sqlalchemy.orm import Session

from app.routes import reviews
from .logger import logger
from .models import FilmReviews, Film, Customer, Language
from .exceptions import ReviewNotFoundException, FilmNotFoundException, CustomerNotFoundException, InvalidFileTypeException
from pathlib import Path
from .logger import logger

def validate_film_exists(db: Session, film_id: int):
    # Check if the film exists
    film = db.query(Film).filter(Film.film_id == film_id).first()
    if not film:
        raise FilmNotFoundException(film_id)
    logger.info(f"Film with ID {film_id} exists.")

def validate_customer_exists(db: Session, customer_id: int):
    # Check if the customer exists
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise CustomerNotFoundException(customer_id)
    logger.info(f"Customer with ID {customer_id} exists.")

def validate_review_exists(db: Session, review_id: int):
    # Check if the review exists
    review = db.query(FilmReviews).filter(FilmReviews.film_review_id == review_id).first()
    if not review:
        raise ReviewNotFoundException(review_id)
    logger.info(f"Review with ID {review_id} exists.")

def validate_file_type(filename: str):
    # Validate the file type of the uploaded file
    allowed_extensions = {".jpg", ".jpeg", ".png"}
    file_extension = Path(filename).suffix.lower()
    if file_extension not in allowed_extensions:
        raise InvalidFileTypeException(filename)
    logger.info(f"File '{filename}' has a valid file type: {file_extension}")
    

def format_get_responses(response: Tuple):
    try:
        result = []
        for review, film_title, release_year, language, customer_first_name, customer_last_name in response:
            result.append({
                "film_review_id": review.film_review_id,
                "film_id": review.film_id,
                "customer_id": review.customer_id,
                "review": review.review,
                "rating": review.rating,
                "attachment_filename": review.attachment_filename,
                "created_at": review.created_at,
                "updated_at": review.updated_at,
                "film_title": film_title,
                "release_year": int(release_year) if release_year is not None else None,
                "language": language,
                "customer_first_name": customer_first_name,
                "customer_last_name": customer_last_name,
                })
            logger.info(f"Formatted review response for review_id: {review.film_review_id}")
            logger.info(f"Review ID: {review.film_review_id}, Film Title: {film_title}, Film Release Year: {release_year}, Customer: {customer_first_name} {customer_last_name}")
        return result
    except Exception as e:
        raise Exception(f"Error formatting response: {str(e)}")