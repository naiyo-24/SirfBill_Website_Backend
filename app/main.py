"""
Main FastAPI Application Entrypoint for SirfBill Website Backend.
Operated by Naiyo24 Pvt. Ltd.
Provides public website APIs for Privacy Policy, Terms & Conditions,
Pricing Tiers, Feature Matrix, Price Calculator, Blueprint, and Inquiries.
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import engine, Base, SessionLocal
from app.models.contact_message import ContactMessage  # noqa: F401
from app.models.account_deletion import AccountDeletionRequestModel  # noqa: F401
from app.models.legal_document import LegalDocument  # noqa: F401
from app.models.pricing_plan import PricingPlan  # noqa: F401
from app.models.demo_booking import DemoBooking  # noqa: F401
from app.data.seed_db import seed_website_data
from app.api.router import api_router

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        Base.metadata.create_all(bind=engine)
        db = SessionLocal()
        try:
            seed_website_data(db)
        finally:
            db.close()
    except Exception as exc:
        logger.warning("Database initialization skipped on startup: %s", exc)
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    description=(
        "Production backend for the SirfBill Website (Naiyo24 Pvt. Ltd.). "
        "Delivers complete Privacy Policy (DPDPA 2023 & GDPR), Terms & Conditions (SaaS License), "
        "Architecture Blueprint, dynamic subscription pricing plans, and 10-point feature matrix."
    ),
    version=settings.VERSION,
    openapi_url=f"{settings.API_PREFIX}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS Middleware for modern frontend frameworks (React, Next.js, Vue)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Router
app.include_router(api_router, prefix=settings.API_PREFIX)


@app.get("/", tags=["Health & Meta"])
def root_status():
    """Root health check and portal index for SirfBill website backend."""
    return {
        "status": "online",
        "platform": "SirfBill Website Backend",
        "company": settings.COMPANY_NAME,
        "version": settings.VERSION,
        "docs_url": "/docs",
        "redoc_url": "/redoc",
        "endpoints": {
            "privacy_policy": f"{settings.API_PREFIX}/legal/privacy-policy",
            "privacy_policy_markdown": f"{settings.API_PREFIX}/legal/privacy-policy/markdown",
            "terms_and_conditions": f"{settings.API_PREFIX}/legal/terms-and-conditions",
            "terms_and_conditions_markdown": f"{settings.API_PREFIX}/legal/terms-and-conditions/markdown",
            "refund_policy": f"{settings.API_PREFIX}/legal/refund-policy",
            "refund_policy_markdown": f"{settings.API_PREFIX}/legal/refund-policy/markdown",
            "data_security_policy": f"{settings.API_PREFIX}/legal/data-security-policy",
            "data_security_policy_markdown": f"{settings.API_PREFIX}/legal/data-security-policy/markdown",
            "architecture_blueprint": f"{settings.API_PREFIX}/legal/blueprint",
            "compliance_summary": f"{settings.API_PREFIX}/legal/compliance-summary",
            "pricing_plans": f"{settings.API_PREFIX}/pricing/plans",
            "pricing_matrix": f"{settings.API_PREFIX}/pricing/matrix",
            "price_calculator": f"{settings.API_PREFIX}/pricing/calculate",
            "website_leads": f"{settings.API_PREFIX}/contact/lead",
            "book_demo": f"{settings.API_PREFIX}/contact/demo",
            "account_deletion": f"{settings.API_PREFIX}/account-deletion/request"
        }
    }
