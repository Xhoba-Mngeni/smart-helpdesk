from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID

class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=10, max_length=5000)

class TicketOut(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str
    priority: Optional[str]
    ai_suggestion: Optional[str]
    status: str
    created_at: datetime

class StatusUpdate(BaseModel):
    status: str
