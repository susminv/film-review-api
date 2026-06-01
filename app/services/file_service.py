from sqlalchemy.orm import Session
from ..models import FilmReviews
from ..exceptions import InvalidFileTypeException, ReviewNotFoundException
from ..utils import validate_file_type, validate_review_exists
from fastapi import HTTPException, File, UploadFile
from fastapi.responses import FileResponse
from pathlib import Path
import uuid

#------------------------------------------File(Photo) Upload for film reviews------------------------------------------#

async def upload_image(db : Session, review_id: int, file: UploadFile):
    try:
        validate_review_exists(db, review_id)
        review = db.query(FilmReviews).filter(FilmReviews.film_review_id == review_id).first()
        # Validate the file type
        validate_file_type(file.filename)
        # Generate a unique filename using UUID
        file_extension = Path(file.filename).suffix
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        # Save the file to the "uploads" directory
        upload_directory = Path("uploads")
        upload_directory.mkdir(parents=True, exist_ok=True)
        file_path = upload_directory / unique_filename
        with open(file_path, "wb") as f:
            f.write(await file.read())
        # Update the review with the new attachment filename
        review.attachment_filename = unique_filename
        db.commit()
        db.refresh(review)
        return review
    except ReviewNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except InvalidFileTypeException as e:
        raise HTTPException(status_code=400, detail=str(e))                 
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

#------------------------------------------File(Photo) Download for film reviews------------------------------------------#
def download_image(db: Session, review_id: int):
    try:
        validate_review_exists(db, review_id)
        review = db.query(FilmReviews).filter(FilmReviews.film_review_id == review_id).first()
        if not review.attachment_filename:
            raise HTTPException(status_code=404, detail=f"No attachment found for review with ID {review_id}")
        file_path = Path("uploads") / review.attachment_filename
        if not file_path.exists():
            raise HTTPException(status_code=404, detail=f"File '{review.attachment_filename}' not found on server")
        return FileResponse(path=file_path, filename=review.attachment_filename, media_type="application/octet-stream")
    except ReviewNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))