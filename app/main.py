from fastapi import FastAPI

from app.routes.reviews import router as reviews_router

app = FastAPI(
    title="Film Review API",
    version="1.0.0",
    description="API for managing film reviews"
)

app.include_router(reviews_router)


@app.get("/")
def health_check():
    return {
        "status": "healthy",
        "message": "Film Review API is running"
    }