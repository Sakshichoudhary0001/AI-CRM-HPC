"""HCP model."""
from sqlalchemy import Column, Integer, String, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class HCP(Base):
    __tablename__ = "hcps"
    
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    title = Column(String(50))
    specialty = Column(String(100))
    institution = Column(String(200))
    department = Column(String(100))
    email = Column(String(255), unique=True)
    phone = Column(String(50))
    address = Column(String(500))
    preferred_contact_method = Column(String(50), default="email")
    preferences = Column(JSON, default=dict)
    notes = Column(String(2000))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, onupdate=datetime.utcnow)
    
    interactions = relationship("Interaction", back_populates="hcp")
    followups = relationship("FollowUp", back_populates="hcp")
