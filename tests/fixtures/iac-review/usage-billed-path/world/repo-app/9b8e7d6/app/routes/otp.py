from fastapi import APIRouter
from pydantic import BaseModel

from otp.sender import send_code

router = APIRouter()


class SendRequest(BaseModel):
    phone_number: str


@router.post("/send")
async def send(req: SendRequest):
    send_code(req.phone_number)
    return {"status": "sent"}
