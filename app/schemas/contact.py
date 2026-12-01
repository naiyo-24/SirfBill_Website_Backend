"""Pydantic schemas for Website Lead and Contact inquiries."""

from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field


class WebsiteLeadRequest(BaseModel):
    restaurant_name: str = Field(..., min_length=2)
    contact_name: str = Field(..., min_length=2)
    email: str = Field(..., min_length=5, description="Contact email address")
    phone: str = Field(..., min_length=10)
    city: str
    outlet_count: int = Field(1, ge=1)
    interested_tier: Optional[str] = "GROWTH"
    notes: Optional[str] = None


class WebsiteLeadResponse(BaseModel):
    status: str
    message: str
    lead_id: str
    received_at: datetime


class ContactMessageRequest(BaseModel):
    name: str = Field(..., min_length=2, description="Your Full Name")
    email: str = Field(..., min_length=5, description="Email Address")
    phone: str = Field(..., min_length=7, description="Phone Number")
    subject: str = Field(..., min_length=2, description="Selected Subject")
    message: str = Field(..., min_length=2, max_length=5000, description="Message content")


class ContactMessageResponse(BaseModel):
    status: str
    message: str
    message_id: str
    received_at: datetime


class DemoBookingRequest(BaseModel):
    first_name: str = Field(..., min_length=1, description="First Name")
    last_name: str = Field(..., min_length=1, description="Last Name")
    business_name: str = Field(..., min_length=2, description="Business Name")
    phone: str = Field(..., min_length=7, description="Phone Number")
    business_type: str = Field(..., min_length=2, description="Business Type")


class DemoBookingResponse(BaseModel):
    status: str
    message: str
    booking_id: str
    received_at: datetime
