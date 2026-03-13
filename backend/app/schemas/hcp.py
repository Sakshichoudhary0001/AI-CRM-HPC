"""HCP Pydantic schemas."""
from datetime import datetime
from typing import Optional, Dict, Any, List
from pydantic import BaseModel

class HCPBase(BaseModel):
    first_name: str
    last_name: str
    title: Optional[str] = None
    specialty: Optional[str] = None
    institution: Optional[str] = None

class HCPCreate(HCPBase):
    department: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    preferred_contact_method: Optional[str] = "email"

class HCPUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    title: Optional[str] = None
    specialty: Optional[str] = None
    institution: Optional[str] = None
    preferences: Optional[Dict[str, Any]] = None

class HCPInDB(HCPBase):
    id: int
    email: Optional[str] = None
    phone: Optional[str] = None
    preferences: Optional[Dict[str, Any]] = None
    notes: Optional[str] = None
    created_at: datetime
    class Config:
        from_attributes = True

class InteractionSummary(BaseModel):
    id: int
    date: datetime
    type: str
    summary: Optional[str] = None

class HCPWithInteractions(HCPInDB):
    total_interactions: int = 0
    recent_interactions: List[InteractionSummary] = []
