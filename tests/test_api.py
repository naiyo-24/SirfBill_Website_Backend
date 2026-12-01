"""Comprehensive test suite for SirfBill Website Backend."""

import os
import tempfile

_temp_db_path = os.path.join(tempfile.gettempdir(), "test_sirfbill_v2.db")
os.environ["DATABASE_URL"] = f"sqlite:///{_temp_db_path}"

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.database import Base, engine


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_root_index(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "online"
    assert data["platform"] == "SirfBill Website Backend"
    assert "endpoints" in data


def test_privacy_policy_json(client):
    response = client.get("/api/legal/privacy-policy")
    assert response.status_code == 200
    data = response.json()
    assert data["entity_name"] == "Naiyo24 Private Limited"
    assert data["effective_date"] == "1 December 2026"
    assert "DPDPA" in data["compliance_frameworks"][0]
    assert len(data["sections"]) == 13
    assert data["sections"][0]["title"] == "1. Introduction"
    assert data["sections"][-1]["title"] == "13. Contact Us"


def test_privacy_policy_markdown(client):
    response = client.get("/api/legal/privacy-policy/markdown")
    assert response.status_code == 200
    assert "# SirfBill Privacy Policy" in response.text
    assert "Naiyo24 Private Limited" in response.text


def test_terms_and_conditions_json(client):
    response = client.get("/api/legal/terms-and-conditions")
    assert response.status_code == 200
    data = response.json()
    assert data["brand_name"] == "SirfBill"
    assert len(data["clauses"]) == 17
    assert data["clauses"][0]["title"] == "1. Acceptance of Terms"
    assert data["clauses"][-1]["title"] == "17. Contact Information"


def test_terms_and_conditions_markdown(client):
    response = client.get("/api/legal/terms-and-conditions/markdown")
    assert response.status_code == 200
    assert "# SirfBill Terms & Conditions" in response.text


def test_refund_policy_json_and_markdown(client):
    response = client.get("/api/legal/refund-policy")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Universal Refund, Cancellation & Payment Policy"
    assert len(data["sections"]) == 11

    md_resp = client.get("/api/legal/refund-policy/markdown")
    assert md_resp.status_code == 200
    assert "# Universal Refund, Cancellation & Payment Policy" in md_resp.text


def test_data_security_policy_json_and_markdown(client):
    response = client.get("/api/legal/data-security-policy")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "SirfBill Data Security Policy"
    assert len(data["sections"]) == 16

    md_resp = client.get("/api/legal/data-security-policy/markdown")
    assert md_resp.status_code == 200
    assert "# SirfBill Data Security Policy" in md_resp.text


def test_architecture_blueprint(client):
    response = client.get("/api/legal/blueprint")
    assert response.status_code == 200
    data = response.json()
    assert "Legal, Governance & Subscription Pricing Blueprint" in data["title"]
    assert "3_subscription_pricing_strategy" in data["sections"]


def test_compliance_summary(client):
    response = client.get("/api/legal/compliance-summary")
    assert response.status_code == 200
    data = response.json()
    assert data["dpdpa_compliant"] is True
    assert data["gdpr_compliant"] is True
    assert data["gst_invoice_retention_years"] == 7


def test_get_subscription_plans(client):
    Base.metadata.create_all(bind=engine)
    response = client.get("/api/pricing/plans")
    assert response.status_code == 200
    plans = response.json()
    assert len(plans) == 3
    tier_levels = [p["tier_level"] for p in plans]
    assert "PHARMACY" in tier_levels
    assert "RESTAURANT" in tier_levels
    assert "CUSTOM" in tier_levels

    pharmacy = next(p for p in plans if p["tier_level"] == "PHARMACY")
    restaurant = next(p for p in plans if p["tier_level"] == "RESTAURANT")
    custom = next(p for p in plans if p["tier_level"] == "CUSTOM")
    assert float(pharmacy["price_annual"]) == 3599.00
    assert float(restaurant["price_annual"]) == 3810.00
    assert custom["contact_required"] is True
    assert len(restaurant["billing_cycles"]) == 4
    assert len(pharmacy["billing_cycles"]) == 4


def test_detailed_pricing(client):
    response = client.get("/api/pricing/detailed")
    assert response.status_code == 200
    data = response.json()
    assert "medicine" in data
    assert "restaurant" in data
    assert "custom" in data
    assert float(data["restaurant"]["billing_cycles"][3]["total_price"]) == 3810.00
    assert float(data["medicine"]["billing_cycles"][3]["total_price"]) == 3599.00


def test_pricing_matrix(client):
    response = client.get("/api/pricing/matrix")
    assert response.status_code == 200
    data = response.json()
    assert "tiers" in data
    assert "feature_matrix" in data
    assert len(data["feature_matrix"]) == 10


def test_price_calculator(client):
    calc_payload = {
        "tier_level": "RESTAURANT",
        "billing_cycle": "12_MONTHS",
        "state": "West Bengal"
    }
    response = client.post("/api/pricing/calculate", json=calc_payload)
    assert response.status_code == 200
    data = response.json()
    assert float(data["base_price"]) == 3299.00
    assert float(data["grand_total"]) == 3810.00


def test_website_lead_capture(client):
    payload = {
        "restaurant_name": "Spice Route Kitchen",
        "contact_name": "Vikram Mehta",
        "email": "vikram@spiceroute.com",
        "phone": "+91 98111 22233",
        "city": "Mumbai",
        "outlet_count": 3,
        "interested_tier": "GROWTH",
        "notes": "Looking for Table Captain ordering and inventory auto-deduction."
    }
    response = client.post("/api/contact/lead", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "RECEIVED"
    assert "Vikram Mehta" in data["message"]
    assert data["lead_id"].startswith("LEAD-")


def test_account_deletion_request(client):
    Base.metadata.create_all(bind=engine)

    payload = {
        "email": "sayarpaul2004@gmail.com",
        "reason": "Testing account deletion"
    }
    response = client.post("/api/account-deletion/request", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SAVED"
    assert data["request_id"].startswith("DEL-")


def test_contact_message_submission(client):
    Base.metadata.create_all(bind=engine)

    payload = {
        "name": "Sayar Paul",
        "email": "sayarpaul2004@gmail.com",
        "phone": "+91 98765 43210",
        "subject": "Product Demo",
        "message": "I would like a demo of SirfBill."
    }
    response = client.post("/api/contact/message", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SAVED"
    assert data["message_id"].startswith("MSG-")


def test_demo_booking_submission(client):
    Base.metadata.create_all(bind=engine)

    payload = {
        "first_name": "John",
        "last_name": "Doe",
        "business_name": "Apollo Pharmacy",
        "phone": "+91 98765 43210",
        "business_type": "Retail Pharmacy & Medical Store"
    }
    response = client.post("/api/contact/demo", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SAVED"
    assert data["booking_id"].startswith("DEMO-")
