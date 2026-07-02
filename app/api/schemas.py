# app/api/schemas.py

"""Pydantic schemas for API requests and responses."""

from pydantic import BaseModel


class RecommendationRequest(BaseModel):
    query: str


class RecommendationResponse(BaseModel):
    recommendations: list[str]
