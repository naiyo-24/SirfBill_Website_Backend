"""Database model for Legal & Policy Documents."""

import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, JSON
from app.core.database import Base


class LegalDocument(Base):
    """Stores Privacy Policy, Terms & Conditions, Refund Policy, Data Security Policy, and Blueprint."""
    __tablename__ = "legal_documents"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    slug = Column(String(100), unique=True, nullable=False, index=True)
    title = Column(String(255), nullable=False)
    version = Column(String(30), nullable=False, default="1.0.0")
    effective_date = Column(String(50), nullable=True)
    content = Column(JSON, nullable=False)
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
