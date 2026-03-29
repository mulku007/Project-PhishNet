from sqlalchemy import Column, Integer, Text, DateTime, String
from sqlalchemy.sql import func
from database import Base

class Signaler(Base):
    __tablename__ = "signaler"

    signaler_id = Column(Integer, primary_key=True, index=True)
    url = Column(String(225), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
