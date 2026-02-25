from datetime import datetime
from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = None
    is_done: bool


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1)
    description: str | None = Field(default=None, min_length=1)
    is_done: bool | None = Field(default=None)


class TaskOut(BaseModel):
    id: int
    title: str
    description: str | None
    is_done: int

    model_config = {"from_attributes": True}
