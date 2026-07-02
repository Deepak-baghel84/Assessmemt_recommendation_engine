# app/main.py

"""Entry point for the assessment recommendation engine."""

from fastapi import FastAPI
from app.api.routes import router

app = FastAPI()
app.include_router(router, prefix="/api")
