from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "smb-analytics",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
)


@celery_app.task(name="ping")
def ping():
    return "pong" 
