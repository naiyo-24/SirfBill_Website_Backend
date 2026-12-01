"""Database model for Website Subscription Pricing Plans."""

import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Boolean, DateTime, Numeric, JSON
from app.core.database import Base


class PricingPlan(Base):
    """Stores Pharmacy, Restaurant, and Custom Enterprise pricing editions for the website."""
    __tablename__ = "pricing_plans"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    tier_level = Column(String(30), unique=True, nullable=False, index=True)  # PHARMACY, RESTAURANT, CUSTOM
    name = Column(String(100), nullable=False)
    tagline = Column(String(255), nullable=True)
    price_monthly = Column(Numeric(10, 2), nullable=True)
    price_annual = Column(Numeric(10, 2), nullable=True)
    price_label = Column(String(50), nullable=True)  # e.g. '₹3,810/year' or 'Contact Us'
    contact_required = Column(Boolean, default=False)
    currency = Column(String(10), default="INR")
    is_popular = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    quotas = Column(JSON, nullable=False, default=dict)
    features = Column(JSON, nullable=False, default=list)
    billing_cycles = Column(JSON, nullable=False, default=list)  # 1M, 3M, 6M, 12M options
    feature_flags = Column(JSON, nullable=False, default=dict)
    updated_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
