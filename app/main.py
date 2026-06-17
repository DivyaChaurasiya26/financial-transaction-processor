from fastapi import FastAPI

from app.db.base import Base
from app.db.session import engine
from app.api.jobs import router as jobs_router
# import models
import app.models

app = FastAPI(
    title="Financial Transaction Processor"
)
app.include_router(jobs_router)
Base.metadata.create_all(
    bind=engine
)

@app.get("/")
def health():
    return {
        "message": "API Running"
    }
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }