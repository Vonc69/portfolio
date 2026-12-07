from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = ""
    priority: int = Field(2, ge=1, le=3)


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    priority: Optional[int] = Field(None, ge=1, le=3)
    done: Optional[bool] = None


class TaskOut(TaskCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    done: bool
    created_at: datetime
