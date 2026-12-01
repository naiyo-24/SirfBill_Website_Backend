"""Aggregated API router for SirfBill website endpoints."""

from fastapi import APIRouter
from app.api.endpoints import legal, pricing, contact, account_deletion

api_router = APIRouter()

api_router.include_router(legal.router, prefix="/legal", tags=["Legal & Governance"])
api_router.include_router(pricing.router, prefix="/pricing", tags=["Subscription Pricing & Matrix"])
api_router.include_router(contact.router, prefix="/contact", tags=["Website Leads & Contact"])
api_router.include_router(account_deletion.router, prefix="/account-deletion", tags=["Account Deletion"])
