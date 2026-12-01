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
        "message": "Welcome to Sirfbill Website backend"
    }
