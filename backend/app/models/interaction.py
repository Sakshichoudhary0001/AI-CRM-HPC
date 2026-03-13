"""Interaction model."""
from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Interaction(Base):
    __tablename__ = "interactions"
    
    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, ForeignKey("hcps.id"), nullable=False)
    user_id = Column(Integer)
    interaction_type = Column(String(50), nullable=False)
    interaction_date = Column(DateTime, nullable=False)
    duration_minutes = Column(Integer)
    location = Column(String(200))
    raw_notes = Column(String(5000))
    summary = Column(String(2000))
    sentiment = Column(String(20))
    sentiment_score = Column(Float)
    key_topics = Column(JSON, default=list)
    products_discussed = Column(JSON, default=list)
    action_items = Column(JSON, default=list)
    follow_up_suggestions = Column(JSON, default=list)
    samples_provided = Column(JSON, default=list)
    materials_shared = Column(JSON, default=list)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, onupdate=datetime.utcnow)
    ai_processed = Column(DateTime)
    
    hcp = relationship("HCP", back_populates="interactions")
