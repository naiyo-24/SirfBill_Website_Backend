"""Seed legal documents and pricing plans into PostgreSQL (sirfbill_db)."""

from sqlalchemy.orm import Session
from app.models.legal_document import LegalDocument
from app.models.pricing_plan import PricingPlan
from app.data.legal_content import (
    PRIVACY_POLICY_DATA,
    TERMS_AND_CONDITIONS_DATA,
    REFUND_POLICY_DATA,
    DATA_SECURITY_POLICY_DATA,
    BLUEPRINT_DATA,
)

WEBSITE_PRICING_EDITIONS = [
    {
        "tier_level": "PHARMACY",
        "name": "Pharmacy Edition",
        "tagline": "Specialized for retail medical stores, chemists, and pharmacies.",
        "price_monthly": 353,
        "price_annual": 3599,
        "price_label": "₹3,599/year",
        "contact_required": False,
        "currency": "INR",
        "is_popular": False,
        "quotas": {"max_outlets": 1, "max_pos_devices": 2},
        "features": [
            "GST Ready Medicine Billing",
            "Batch & Expiry Date Alerts",
            "Salt Substitute Suggestions",
            "Automated Supplier Returns",
        ],
        "billing_cycles": [
            {
                "cycle": "1_MONTH",
                "label": "1 Month",
                "duration_days": 30,
                "original_price": 299.15,
                "discount_percent": 0,
                "discount_amount": 0.00,
                "base_price": 299.15,
                "gst_rate": 18.0,
                "gst_amount": 53.85,
                "total_price": 353,
                "gst_included": True,
                "badge": None,
                "features": [
                    "Full Billing Counter Access",
                    "Lab Test & CRM Modules",
                    "GST-Ready Invoices & Reports",
                ],
            },
            {
                "cycle": "3_MONTHS",
                "label": "3 Months",
                "duration_days": 90,
                "original_price": 896.61,
                "discount_percent": 0,
                "discount_amount": 0.00,
                "base_price": 896.61,
                "gst_rate": 18.0,
                "gst_amount": 161.39,
                "total_price": 1058,
                "gst_included": True,
                "badge": None,
                "features": [
                    "Full Billing Counter Access",
                    "Lab Test & CRM Modules",
                    "GST-Ready Invoices & Reports",
                ],
            },
            {
                "cycle": "6_MONTHS",
                "label": "6 Months",
                "duration_days": 180,
                "original_price": 1793.79,
                "discount_percent": 10,
                "discount_amount": 179.38,
                "base_price": 1614.41,
                "gst_rate": 18.0,
                "gst_amount": 290.59,
                "total_price": 1905,
                "gst_included": True,
                "badge": "10% OFF",
                "features": [
                    "Full Billing Counter Access",
                    "Lab Test & CRM Modules",
                    "Cloud Sync Across Devices",
                ],
            },
            {
                "cycle": "12_MONTHS",
                "label": "12 Months",
                "duration_days": 365,
                "original_price": 3588.24,
                "discount_percent": 15,
                "discount_amount": 538.24,
                "base_price": 3050.00,
                "gst_rate": 18.0,
                "gst_amount": 549.00,
                "total_price": 3599,
                "gst_included": True,
                "badge": "15% OFF • BEST VALUE",
                "features": [
                    "Full Billing Counter Access",
                    "Lab Test & CRM Modules",
                    "Cloud Sync Across Devices",
                ],
            },
        ],
        "feature_flags": {"gst_billing": True, "lab_test": True, "crm": True},
    },
    {
        "tier_level": "RESTAURANT",
        "name": "Restaurant Edition",
        "tagline": "Engineered for cafes, restaurants, and food counters with KOTs.",
        "price_monthly": 353,
        "price_annual": 3810,
        "price_label": "₹3,810/year",
        "contact_required": False,
        "currency": "INR",
        "is_popular": True,
        "quotas": {"max_outlets": 1, "max_pos_devices": 9999},
        "features": [
            "Table Floor Map Management",
            "Instant Kitchen KOT Printing",
            "Split Bill & Fast Checkout",
            "Recipe & Ingredient Tracking",
        ],
        "billing_cycles": [
            {
                "cycle": "1_MONTH",
                "label": "1 Month Pro",
                "duration_days": 30,
                "original_price": 299.00,
                "discount_percent": 0,
                "discount_amount": 0.00,
                "base_price": 299.00,
                "gst_rate": 18.0,
                "gst_amount": 54.00,
                "total_price": 353,
                "gst_included": True,
                "badge": None,
                "features": [
                    "Touch POS Billing & Multi-Station KOTs",
                    "Automatic Recipe BOM Deductions",
                    "Live Kitchen Display Screen (KDS)",
                    "Physical Stock Audit & Loss Tracking",
                ],
            },
            {
                "cycle": "3_MONTHS",
                "label": "3 Months Pro",
                "duration_days": 90,
                "original_price": 897.00,
                "discount_percent": 0,
                "discount_amount": 0.00,
                "base_price": 897.00,
                "gst_rate": 18.0,
                "gst_amount": 161.00,
                "total_price": 1058,
                "gst_included": True,
                "badge": "MOST POPULAR • 3 MONTHS",
                "features": [
                    "Touch POS Billing & Multi-Station KOTs",
                    "Automatic Recipe BOM Deductions",
                    "Live Kitchen Display Screen (KDS)",
                    "Physical Stock Audit & Loss Tracking",
                ],
            },
            {
                "cycle": "6_MONTHS",
                "label": "6 Months Pro",
                "duration_days": 180,
                "original_price": 1794.00,
                "discount_percent": 5,
                "discount_amount": 90.00,
                "base_price": 1704.00,
                "gst_rate": 18.0,
                "gst_amount": 307.00,
                "total_price": 2011,
                "gst_included": True,
                "badge": "SAVE 5% • SEMI-ANNUAL",
                "features": [
                    "Touch POS Billing & Multi-Station KOTs",
                    "Automatic Recipe BOM Deductions",
                    "Live Kitchen Display Screen (KDS)",
                    "Physical Stock Audit & Loss Tracking",
                ],
            },
            {
                "cycle": "12_MONTHS",
                "label": "1 Year Pro",
                "duration_days": 365,
                "original_price": 3588.00,
                "discount_percent": 10,
                "discount_amount": 289.00,
                "base_price": 3299.00,
                "gst_rate": 18.0,
                "gst_amount": 511.00,
                "total_price": 3810,
                "gst_included": True,
                "badge": "BEST VALUE • 10% OFF",
                "features": [
                    "Touch POS Billing & Multi-Station KOTs",
                    "Automatic Recipe BOM Deductions",
                    "Live Kitchen Display Screen (KDS)",
                    "Physical Stock Audit & Loss Tracking",
                ],
            },
        ],
        "feature_flags": {"kds": True, "recipe_bom": True, "stock_audit": True},
    },
    {
        "tier_level": "CUSTOM",
        "name": "Custom Enterprise",
        "tagline": "Fully customizable billing software tailored to your workflows and billing type.",
        "price_monthly": None,
        "price_annual": None,
        "price_label": "Contact Us",
        "contact_required": True,
        "currency": "INR",
        "is_popular": False,
        "quotas": {"max_outlets": 9999, "max_pos_devices": 9999},
        "features": [
            "Custom Invoice Template Designer",
            "Configurable Product & Custom Fields",
            "Multi-Branch Centralized Sync",
            "REST APIs & Dedicated Manager",
        ],
        "billing_cycles": [],
        "feature_flags": {"custom_workflows": True, "api_access": True, "dedicated_manager": True},
    },
]


def seed_website_data(db: Session) -> None:
    """Upsert all legal documents and pricing plans into the database."""
    docs = [
        ("privacy-policy", PRIVACY_POLICY_DATA),
        ("terms-and-conditions", TERMS_AND_CONDITIONS_DATA),
        ("refund-policy", REFUND_POLICY_DATA),
        ("data-security-policy", DATA_SECURITY_POLICY_DATA),
        ("blueprint", BLUEPRINT_DATA),
    ]

    for slug, data in docs:
        existing = db.query(LegalDocument).filter(LegalDocument.slug == slug).first()
        if existing:
            existing.title = data["title"]
            existing.version = data.get("version", "1.0.0")
            existing.effective_date = data.get("effective_date")
            existing.content = data
        else:
            db.add(
                LegalDocument(
                    slug=slug,
                    title=data["title"],
                    version=data.get("version", "1.0.0"),
                    effective_date=data.get("effective_date"),
                    content=data,
                )
            )

    for p in WEBSITE_PRICING_EDITIONS:
        existing_plan = db.query(PricingPlan).filter(PricingPlan.tier_level == p["tier_level"]).first()
        if existing_plan:
            existing_plan.name = p["name"]
            existing_plan.tagline = p["tagline"]
            existing_plan.price_monthly = p["price_monthly"]
            existing_plan.price_annual = p["price_annual"]
            existing_plan.price_label = p["price_label"]
            existing_plan.contact_required = p["contact_required"]
            existing_plan.currency = p["currency"]
            existing_plan.is_popular = p["is_popular"]
            existing_plan.quotas = p["quotas"]
            existing_plan.features = p["features"]
            existing_plan.billing_cycles = p["billing_cycles"]
            existing_plan.feature_flags = p["feature_flags"]
        else:
            db.add(PricingPlan(**p))

    db.commit()
