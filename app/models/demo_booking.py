"""Database model for 'Book Your Demo' form submissions."""

import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime
from app.core.database import Base


class DemoBooking(Base):
    """Stores 'Book Your Demo' requests submitted from the SirfBill website."""
    __tablename__ = "demo_bookings"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    booking_id = Column(String(30), unique=True, nullable=False, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    business_name = Column(String(200), nullable=False)
    phone = Column(String(30), nullable=False)
    business_type = Column(String(150), nullable=False)
    status = Column(String(30), nullable=False, default="SCHEDULED")
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
