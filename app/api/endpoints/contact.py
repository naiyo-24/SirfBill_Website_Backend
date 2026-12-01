"""
Contact, Leads, and Enterprise Custom Quote endpoints for the SirfBill website.
"""

import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.contact_message import ContactMessage
from app.models.demo_booking import DemoBooking
from app.schemas.contact import (
    WebsiteLeadRequest,
    WebsiteLeadResponse,
    ContactMessageRequest,
    ContactMessageResponse,
    DemoBookingRequest,
    DemoBookingResponse,
)

router = APIRouter()


@router.post("/lead", response_model=WebsiteLeadResponse)
def capture_website_lead(payload: WebsiteLeadRequest):
    """
    Capture website inbound inquiries (free demo bookings, sales calls, enterprise quotes).
    """
    now = datetime.now(timezone.utc)
    lead_id = f"LEAD-{now.year}-{uuid.uuid4().hex[:6].upper()}"
    return WebsiteLeadResponse(
        status="RECEIVED",
        message=f"Thank you, {payload.contact_name}. A SirfBill restaurant solutions specialist will contact you at {payload.phone} within 2 business hours.",
        lead_id=lead_id,
        received_at=now
    )


@router.post("/message", response_model=ContactMessageResponse)
def send_contact_message(payload: ContactMessageRequest, db: Session = Depends(get_db)):
    """
    Receive 'Get in Touch / Send us a message' form submissions from the Contact page
    and store them in the database.
    """
    now = datetime.now(timezone.utc)
    message_id = f"MSG-{now.year}-{uuid.uuid4().hex[:6].upper()}"

    try:
        record = ContactMessage(
            message_id=message_id,
            name=payload.name,
            email=payload.email,
            phone=payload.phone,
            subject=payload.subject,
            message=payload.message,
            created_at=now,
        )
        db.add(record)
        db.commit()
        db.refresh(record)
    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save contact message: {exc}",
        )

    return ContactMessageResponse(
        status="SAVED",
        message=f"Thank you, {payload.name}. Your message has been received and our team will get back to you within 24 hours.",
        message_id=message_id,
        received_at=now,
    )


@router.post("/demo", response_model=DemoBookingResponse)
def book_demo(payload: DemoBookingRequest, db: Session = Depends(get_db)):
    """
    Receive 'Book Your Demo' form submissions from the website
    and store them in the database.
    """
    now = datetime.now(timezone.utc)
    booking_id = f"DEMO-{now.year}-{uuid.uuid4().hex[:6].upper()}"

    try:
        record = DemoBooking(
            booking_id=booking_id,
            first_name=payload.first_name,
            last_name=payload.last_name,
            business_name=payload.business_name,
            phone=payload.phone,
            business_type=payload.business_type,
            status="SCHEDULED",
            created_at=now,
        )
        db.add(record)
        db.commit()
        db.refresh(record)
    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save demo booking: {exc}",
        )

    return DemoBookingResponse(
        status="SAVED",
        message=(
            f"Thank you, {payload.first_name}. Your 1-on-1 demo for {payload.business_name} "
            f"({booking_id}) has been scheduled. Our product expert will call you at {payload.phone}."
        ),
        booking_id=booking_id,
        received_at=now,
    )
