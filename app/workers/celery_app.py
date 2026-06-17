import os

from celery import Celery

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://redis:6379/0"
)

celery = Celery(
    "finance_processor",
    broker=REDIS_URL,
    backend=REDIS_URL
)