"""Pydantic schemas: validation of incoming data and shape of responses."""
from enum import Enum
from typing import Optional

from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator


class Priority(str, Enum):
    low = "Low"
    medium = "Medium"
    high = "High"


class Status(str, Enum):
    open = "Open"
    in_progress = "In Progress"
    resolved = "Resolved"


class TicketCreate(BaseModel):
    customer_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    subject: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1, max_length=2000)
    priority: Priority

    # Strip spaces and reject values that are only whitespace.
    @field_validator("customer_name", "subject", "description", mode="before")
    @classmethod
    def not_blank(cls, v):
        if isinstance(v, str):
            v = v.strip()
            if not v:
                raise ValueError("must not be blank")
        return v


class TicketUpdate(BaseModel):
    status: Optional[Status] = None
    priority: Optional[Priority] = None

    @model_validator(mode="after")
    def at_least_one_field(self):
        if self.status is None and self.priority is None:
            raise ValueError("Provide at least one of 'status' or 'priority'")
        return self


class TicketOut(BaseModel):
    ticket_id: str
    customer_name: str
    email: str
    subject: str
    description: str
    priority: Priority
    status: Status
    created_at: str


class SummaryReport(BaseModel):
    total_tickets: int
    open: int
    in_progress: int
    resolved: int
    high_priority: int
