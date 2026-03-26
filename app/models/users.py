from sqlalchemy import Column, Integer, String, TIMESTAMP, func, ForeignKey
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    role = Column(String(50), default="user")
    created_at = Column(TIMESTAMP, default=func.current_timestamp())
