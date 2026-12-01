"""Account Deletion endpoint for the SirfBill website."""

import uuid
from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.account_deletion import AccountDeletionRequestModel
from app.schemas.account_deletion import AccountDeletionRequest, AccountDeletionResponse

router = APIRouter()


@router.post("/request", response_model=AccountDeletionResponse)
def request_account_deletion(payload: AccountDeletionRequest, db: Session = Depends(get_db)):
    """
    Receive an account deletion form submission from the website and
    store it in the database.
    """
    now = datetime.now(timezone.utc)
    request_id = f"DEL-{now.year}-{uuid.uuid4().hex[:6].upper()}"

    try:
        record = AccountDeletionRequestModel(
            request_id=request_id,
            email=payload.email,
            reason=payload.reason,
            status="PENDING",
            created_at=now,
        )
        db.add(record)
        db.commit()
        db.refresh(record)
    except Exception as exc:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to save account deletion request: {exc}",
        )

    return AccountDeletionResponse(
        status="SAVED",
        message=(
            f"Your account deletion request ({request_id}) has been received. "
            "Your data will be permanently wiped from our active servers within 7 days."
        ),
        request_id=request_id,
        received_at=now,
    )
