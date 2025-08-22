from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import inquiry

app = FastAPI(title="Smart Assist API")

app.add_middleware(
  CORSMiddleware,
  allow_origins=[],  # Add local origins
  allow_credentials=True,
  allow_methods=["*"],  # Allow all HTTP methods
  allow_headers=["*"],  # Allow all headers
)
app.include_router(inquiry.router)
