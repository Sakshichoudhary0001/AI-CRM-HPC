"""Interaction Pydantic schemas."""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel

class InteractionBase(BaseModel):
    hcp_id: int
    interaction_type: str
    interaction_date: datetime
    duration_minutes: Optional[int] = None
    location: Optional[str] = None
    raw_notes: Optional[str] = None

class InteractionCreate(InteractionBase):
    user_id: Optional[int] = None
    samples_provided: Optional[List[str]] = None
    materials_shared: Optional[List[str]] = None

class InteractionUpdate(BaseModel):
    interaction_type: Optional[str] = None
    raw_notes: Optional[str] = None
    summary: Optional[str] = None

class InteractionInDB(InteractionBase):
    id: int
    summary: Optional[str] = None
    sentiment: Optional[str] = None
    sentiment_score: Optional[float] = None
    key_topics: Optional[List[str]] = None
    products_discussed: Optional[List[str]] = None
    action_items: Optional[List[str]] = None
    created_at: datetime
    class Config:
        from_attributes = True

class EnrichmentResult(BaseModel):
    summary: str
    sentiment: str
    sentiment_score: float
    key_topics: List[str]
    products_discussed: List[str]
    action_items: List[str]
    follow_up_suggestions: List[str]
