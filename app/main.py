from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from app.routes.reviews import router as reviews_router

app = FastAPI(
    title="Film Review API",
    version="1.0.0",
    description="API for managing film reviews"
)

app.include_router(reviews_router)

#------------------------------------------Handle pydantic validation errors------------------------------------------#

@app.exception_handler(ValidationError)
async def validation_exception_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=400,
        content={"detail": exc.errors()}
    )


@app.get("/")
def health_check():
    return {
        "status": "healthy",
        "message": "Film Review API is running"
    }