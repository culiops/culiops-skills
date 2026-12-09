from fastapi import FastAPI

from app.limits import limiter
from app.middleware import AuthMiddleware
from app.routes import health, login, otp, profile

app = FastAPI()
app.state.limiter = limiter
app.add_middleware(AuthMiddleware)

app.include_router(health.router)
app.include_router(login.router, prefix="/v1/login")
app.include_router(profile.router, prefix="/v1/profile")
app.include_router(otp.router, prefix="/v1/otp")
