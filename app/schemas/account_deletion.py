"""Pydantic schemas for Account Deletion requests."""

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field, field_validator


class AccountDeletionRequest(BaseModel):
    email: str = Field(..., min_length=5, description="Registered email address of the account")
    reason: Optional[str] = Field(None, max_length=2000, description="Optional reason for account deletion")

    @field_validator("email")
    @classmethod
    def validate_email_format(cls, v: str) -> str:
        v = v.strip()
        if "@" not in v or "." not in v.split("@")[-1]:
            raise ValueError("Please provide a valid email address.")
        return v


class AccountDeletionResponse(BaseModel):
    status: str
    message: str
    request_id: str
    received_at: datetime
