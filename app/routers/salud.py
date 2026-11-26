
from fastapi import APIRouter

from app.database import mongo, r

router = APIRouter(tags=["salud"])


@router.get("/ping")
def ping():
    mongo.admin.command("ping")
    r.ping()
    return {"mongo": "ok", "redis": "ok"}
