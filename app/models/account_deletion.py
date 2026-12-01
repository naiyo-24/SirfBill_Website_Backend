"""Database model for Account Deletion requests."""

import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, Text
from app.core.database import Base


class AccountDeletionRequestModel(Base):
    """Stores account deletion requests submitted from the SirfBill website."""
    __tablename__ = "account_deletion_requests"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    request_id = Column(String(30), unique=True, nullable=False, index=True)
    email = Column(String(150), nullable=False, index=True)
    reason = Column(Text, nullable=True)
    status = Column(String(30), nullable=False, default="PENDING")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
