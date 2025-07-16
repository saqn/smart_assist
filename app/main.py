from fastapi import FastAPI
from app.api import inquiry

app = FastAPI(title="Smart Assist API")

app.include_router(inquiry.router)
