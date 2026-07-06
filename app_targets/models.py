from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Target(Base):
    __tablename__ = "targets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    url_or_ip = Column(String)
    
    findings = relationship("Finding", back_populates="target", cascade="all, delete-orphan")