"""
Public Pricing and Subscription Plans endpoints for SirfBill website.
Reads directly from PostgreSQL (pricing_plans) with 1M, 3M, 6M, and 12M cycles.
"""

from decimal import Decimal
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.pricing_plan import PricingPlan
from app.data.legal_content import BLUEPRINT_DATA
from app.data.seed_db import WEBSITE_PRICING_EDITIONS
from app.schemas.pricing import (
    PricingTierResponse,
    DetailedPricingResponse,
    PricingMatrixResponse,
    PriceCalculationRequest,
    PriceCalculationResponse,
    BillingCycleOption,
)

router = APIRouter()


def _format_plan(p: PricingPlan) -> PricingTierResponse:
    return PricingTierResponse(
        tier_level=p.tier_level,
        name=p.name,
        tagline=p.tagline or "",
        price_monthly=Decimal(str(p.price_monthly)) if p.price_monthly is not None else None,
        price_annual=Decimal(str(p.price_annual)) if p.price_annual is not None else None,
        price_label=p.price_label,
        contact_required=p.contact_required,
        currency=p.currency or "INR",
        is_popular=p.is_popular,
        quotas=p.quotas or {},
        features=p.features or [],
        billing_cycles=[BillingCycleOption(**c) for c in (p.billing_cycles or [])],
        feature_flags=p.feature_flags or {},
    )


def _get_all_plans(db: Session) -> List[PricingTierResponse]:
    plans = db.query(PricingPlan).filter(PricingPlan.is_active == True).all()
    if not plans:
        return [
            PricingTierResponse(
                tier_level=t["tier_level"],
                name=t["name"],
                tagline=t["tagline"],
                price_monthly=Decimal(str(t["price_monthly"])) if t["price_monthly"] is not None else None,
                price_annual=Decimal(str(t["price_annual"])) if t["price_annual"] is not None else None,
                price_label=t["price_label"],
                contact_required=t["contact_required"],
                currency=t["currency"],
                is_popular=t["is_popular"],
                quotas=t["quotas"],
                features=t["features"],
                billing_cycles=[BillingCycleOption(**c) for c in t["billing_cycles"]],
                feature_flags=t["feature_flags"],
            )
            for t in WEBSITE_PRICING_EDITIONS
        ]
    order = {"PHARMACY": 0, "RESTAURANT": 1, "CUSTOM": 2}
    plans.sort(key=lambda x: order.get(x.tier_level, 99))
    return [_format_plan(p) for p in plans]


@router.get("/plans", response_model=List[PricingTierResponse])
def get_subscription_plans(db: Session = Depends(get_db)):
    """
    List all 3 website pricing editions (Pharmacy ₹3,599/yr, Restaurant ₹3,810/yr, Custom Contact Us)
    along with their 1M, 3M, 6M, and 12M billing cycles.
    """
    return _get_all_plans(db)


@router.get("/detailed", response_model=DetailedPricingResponse)
def get_detailed_pricing(db: Session = Depends(get_db)):
    """
    Retrieve the 3-part detailed pricing breakdown (Medicine, Restaurant, Custom Software)
    for the 'View Detailed Pricing' page.
    """
    plans = {p.tier_level: p for p in _get_all_plans(db)}
    return DetailedPricingResponse(
        medicine=plans["PHARMACY"],
        restaurant=plans["RESTAURANT"],
        custom=plans["CUSTOM"],
    )


@router.get("/matrix", response_model=PricingMatrixResponse)
def get_pricing_matrix(db: Session = Depends(get_db)):
    """Retrieve feature comparison matrix."""
    matrix = BLUEPRINT_DATA["sections"]["3_subscription_pricing_strategy"]["feature_matrix"]
    return {
        "tiers": _get_all_plans(db),
        "feature_matrix": matrix,
    }


@router.post("/calculate", response_model=PriceCalculationResponse)
def calculate_pricing(payload: PriceCalculationRequest, db: Session = Depends(get_db)):
    """
    Calculate GST breakdown for a selected edition (PHARMACY or RESTAURANT)
    and billing cycle (1_MONTH, 3_MONTHS, 6_MONTHS, 12_MONTHS).
    """
    plans = {p.tier_level: p for p in _get_all_plans(db)}
    tier = plans.get(payload.tier_level.upper())
    if not tier:
        raise HTTPException(status_code=404, detail=f"Tier '{payload.tier_level}' not found.")
    if tier.contact_required:
        raise HTTPException(status_code=400, detail="Custom Enterprise pricing requires contacting sales.")

    cycle = next((c for c in tier.billing_cycles if c.cycle == payload.billing_cycle.upper()), None)
    if not cycle:
        raise HTTPException(status_code=404, detail=f"Billing cycle '{payload.billing_cycle}' not found.")

    base_price = Decimal(str(cycle.base_price))
    grand_total = Decimal(str(cycle.total_price))
    total_tax = (grand_total - base_price).quantize(Decimal("0.01"))
    gst_rate = Decimal("18.00")

    is_intra_state = payload.state.strip().lower() == "karnataka"
    if is_intra_state:
        cgst = (total_tax / Decimal("2.00")).quantize(Decimal("0.01"))
        sgst = (total_tax - cgst).quantize(Decimal("0.01"))
        igst = Decimal("0.00")
    else:
        cgst = Decimal("0.00")
        sgst = Decimal("0.00")
        igst = total_tax

    return PriceCalculationResponse(
        tier_level=tier.tier_level,
        billing_cycle=cycle.cycle,
        base_price=base_price,
        gst_rate=gst_rate,
        cgst=cgst,
        sgst=sgst,
        igst=igst,
        total_tax=total_tax,
        grand_total=grand_total,
    )
