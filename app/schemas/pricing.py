"""Pydantic schemas for Website Subscription Pricing and Matrix."""

from typing import List, Optional, Dict, Any
from decimal import Decimal
from pydantic import BaseModel, Field


class BillingCycleOption(BaseModel):
    cycle: str
    label: str
    duration_days: int
    original_price: Optional[float] = None
    discount_percent: float = 0.0
    discount_amount: float = 0.0
    base_price: float
    gst_rate: float = 18.0
    gst_amount: float = 0.0
    total_price: float
    gst_included: bool = True
    badge: Optional[str] = None
    features: List[str] = []


class PricingTierResponse(BaseModel):
    tier_level: str
    name: str
    tagline: str
    price_monthly: Optional[float] = None
    price_annual: Optional[float] = None
    price_label: Optional[str] = None
    contact_required: bool = False
    currency: str = "INR"
    is_popular: bool = False
    quotas: Dict[str, Any] = {}
    features: List[str] = []
    billing_cycles: List[BillingCycleOption] = []
    feature_flags: Dict[str, Any] = {}


class DetailedPricingResponse(BaseModel):
    medicine: PricingTierResponse
    restaurant: PricingTierResponse
    custom: PricingTierResponse


class FeatureMatrixItem(BaseModel):
    feature: str
    starter: str
    growth: str
    enterprise: str


class PricingMatrixResponse(BaseModel):
    tiers: List[PricingTierResponse]
    feature_matrix: List[FeatureMatrixItem]


class PriceCalculationRequest(BaseModel):
    tier_level: str = Field(..., description="'PHARMACY' or 'RESTAURANT'")
    billing_cycle: str = Field("12_MONTHS", description="'1_MONTH', '3_MONTHS', '6_MONTHS', or '12_MONTHS'")
    state: str = Field("West Bengal", description="Customer state for GST calculation")


class PriceCalculationResponse(BaseModel):
    tier_level: str
    billing_cycle: str
    base_price: Decimal
    gst_rate: Decimal
    cgst: Decimal
    sgst: Decimal
    igst: Decimal
    total_tax: Decimal
    grand_total: Decimal
