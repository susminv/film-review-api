import csv

from datetime import datetime
from pathlib import Path
from fastapi import HTTPException
from fastapi.responses import FileResponse
from pytest import Session

from app.models import Customer, Film, FilmReviews, Language

#------------------------------------------Download csv of all reviews------------------------------------------#
def download_csv(db: Session):
    try:
        reviews_to_download = (db.query(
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
            .all()
            )
        # Create a CSV file in memory
        csv_file_path = Path("exports")/f"film_reviews{datetime.now().strftime('%Y-%m-%d-%H-%M%S')}.csv"
        csv_file_path.parent.mkdir(parents=True, exist_ok=True)
        with open(csv_file_path, mode='w', newline='', encoding='utf-8') as csvfile:
            csv_writer = csv.writer(csvfile)
            # csv headER
            csv_writer.writerow(["Review ID", "Film ID", "Customer ID", "Review", "Rating", "Attachment Filename", "Film Title", "Release Year", "Language", "Customer First Name", "Customer Last Name"])
            # Write the review data
            for review in reviews_to_download:
                csv_writer.writerow([
                    review.FilmReviews.film_review_id,
                    review.FilmReviews.film_id,
                    review.FilmReviews.customer_id,
                    review.FilmReviews.review,
                    review.FilmReviews.rating,
                    review.FilmReviews.attachment_filename,
                    review.film_title,
                    review.release_year,
                    review.language,
                    review.customer_first_name,
                    review.customer_last_name
                ])
        return FileResponse(path=csv_file_path, filename=csv_file_path.name, media_type="text/csv")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))