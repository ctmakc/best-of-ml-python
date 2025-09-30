from datetime import datetime
from typing import Optional

from email_validator import validate_email, EmailNotValidError
from pydantic import BaseModel, Field, field_validator


class LeadCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=200)
    email: Optional[str] = Field(default=None)
    phone: Optional[str] = Field(default=None, max_length=50)
    source: Optional[str] = Field(default=None, max_length=100)
    message: Optional[str] = Field(default=None, max_length=5000)

    @field_validator("email")
    @classmethod
    def validate_email_address(cls, value: Optional[str]):
        if not value:
            return value
        try:
            validate_email(value, allow_smtputf8=False)
        except EmailNotValidError as exc:
            raise ValueError(str(exc))
        return value


class LeadOut(BaseModel):
    id: int
    full_name: str
    email: Optional[str]
    phone: Optional[str]
    source: Optional[str]
    message: Optional[str]
    status: str
    created_at: datetime
    last_contacted_at: Optional[datetime]
    num_followups_sent: int

    class Config:
        from_attributes = True


class ChatMessage(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    locale: str = Field(default="ru")


class ChatResponse(BaseModel):
    reply: str
    intent: str
