from fastapi import APIRouter, Request
from pydantic import BaseModel

from app.limits import limiter

router = APIRouter()


class StartRequest(BaseModel):
    username: str
    password: str


@router.post("/start")
@limiter.limit("5/minute")
async def start(request: Request, req: StartRequest):
    return {"next": "otp"}
