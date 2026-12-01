# SirfBill Website Backend
### Public Website API for SirfBill Restaurant Platform (Naiyo24 Pvt. Ltd.)

A lightweight, high-performance FastAPI service designed specifically for the **SirfBill public website**. It provides clean, instant REST APIs to power the website's:
1. **Privacy Policy** (DPDPA 2023 & GDPR Aligned, JSON & Markdown)
2. **Terms & Conditions / Terms of Service** (6 core legal clauses, JSON & Markdown)
3. **Subscription Pricing Plans** (Starter ₹999/mo, Growth ₹2,499/mo, Enterprise ₹5,999/mo)
4. **10-Point Feature Comparison Matrix**
5. **Dynamic Price & GST Calculator** (Computes base tier, add-ons, and 18% CGST/SGST or IGST)
6. **Architecture & Governance Blueprint**
7. **Website Inbound Leads & Demo Inquiries**

---

## 📂 Project Structure

```
SirfBill_Website_Backend/
├── app/
│   ├── main.py                     # FastAPI application entrypoint & CORS
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py               # Application settings, tax rates & company metadata
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── legal.py                # Pydantic schemas for Privacy Policy, Terms & Blueprint
│   │   ├── pricing.py              # Schemas for Pricing Tiers, Matrix & Calculator
│   │   └── contact.py              # Schemas for Inbound Leads
│   ├── data/
│   │   ├── __init__.py
│   │   └── legal_content.py        # Complete legal text & pricing blueprint data
│   └── api/
│       ├── __init__.py
│       ├── router.py               # Clean API router
│       └── endpoints/
│           ├── __init__.py
│           ├── legal.py            # Privacy Policy, Terms, Blueprint (JSON & Markdown)
│           ├── pricing.py          # Plans, Feature Matrix & Price Calculator
│           └── contact.py          # Website Inbound Leads & Demo Inquiries
├── tests/
│   ├── __init__.py
│   └── test_api.py                 # Automated test suite (11 passing tests)
├── .env.example
├── Dockerfile
├── pytest.ini
├── requirements.txt
├── run.sh                          # One-click startup script
└── README.md
```

---

## 🚀 Quick Start

```bash
# 1. Activate virtual environment
source .venv/bin/activate

# 2. Run the server
./run.sh
# or: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

---

## 📡 Website Endpoints

* **Swagger Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)
* **ReDoc Docs:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
* **Health & Meta Index:** [http://localhost:8000/](http://localhost:8000/)

### 1. Legal Documents for Website Pages
* `GET /api/legal/privacy-policy` — Structured JSON for Privacy Policy page
* `GET /api/legal/privacy-policy/markdown` — Raw Markdown for direct frontend rendering
* `GET /api/legal/terms-and-conditions` — Structured JSON for Terms & Conditions page
* `GET /api/legal/terms-and-conditions/markdown` — Raw Markdown for Terms of Service
* `GET /api/legal/blueprint` — Complete Architectural & Governance Blueprint
* `GET /api/legal/compliance-summary` — Compliance trust badges (DPDPA 2023, GDPR, PCI-DSS Level 1)

### 2. Pricing & Plans for Website Cards & Tables
* `GET /api/pricing/plans` — Starter, Growth, and Enterprise cards data
* `GET /api/pricing/matrix` — 10-point feature comparison table
* `POST /api/pricing/calculate` — Live calculator calculating base cost, add-on branches, and 18% GST

### 3. Contact & Leads
* `POST /api/contact/lead` — Captures demo booking requests and sales inquiries from website visitors

---

## 🧪 Running Tests

```bash
pytest -v
```
All 11 tests pass in ~0.3s with zero database dependencies.
