from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class TodoBase(SQLModel):
    content: str

class TodoCreate(TodoBase):
    creation_timestamp: datetime  # ISO format string

class Todo(TodoBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    creation_timestamp: datetime
