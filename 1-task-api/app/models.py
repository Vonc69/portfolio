from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Integer, String, Text

from .database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, default="")
    priority = Column(Integer, default=2)  # 1 = high, 2 = normal, 3 = low
    done = Column(Boolean, default=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
