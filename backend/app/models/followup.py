"""FollowUp model."""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class FollowUp(Base):
    __tablename__ = "followups"
    
    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, ForeignKey("hcps.id"), nullable=False)
    user_id = Column(Integer)
    interaction_id = Column(Integer, ForeignKey("interactions.id"))
    followup_type = Column(String(50), nullable=False)
    scheduled_date = Column(DateTime, nullable=False)
    completed_date = Column(DateTime)
    status = Column(String(20), default="pending")
    priority = Column(String(20), default="medium")
    notes = Column(String(1000))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    hcp = relationship("HCP", back_populates="followups")
