from typing import List
from pydantic import BaseModel


class Feature(BaseModel):
    id: int
    name: str
    enabled: bool


class FeatureListResponse(BaseModel):
    items: List[Feature]


class HealthResponse(BaseModel):
    status: str