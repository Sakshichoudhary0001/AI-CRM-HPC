"""Product model."""
from sqlalchemy import Column, Integer, String, Boolean, JSON
from app.database import Base

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    generic_name = Column(String(200))
    category = Column(String(100))
    therapeutic_area = Column(String(100))
    description = Column(String(2000))
    indications = Column(JSON, default=list)
    key_messages = Column(JSON, default=list)
    is_active = Column(Boolean, default=True)
