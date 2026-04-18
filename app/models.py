from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    topic = Column(String(255), nullable=False)
    audience = Column(String(255), nullable=True)
    difficulty = Column(String(100), nullable=True)
    language = Column(String(50), nullable=False, default="es")
    status = Column(String(50), nullable=False, default="generated")
    raw_content_json = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())