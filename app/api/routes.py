# app/api/routes.py

"""API routes for the assessment recommendation engine."""

from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "ok"}
