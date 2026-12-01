"""
Legal and Governance endpoints for SirfBill website.
Delivers Privacy Policy, Terms & Conditions, Universal Refund & Cancellation Policy,
Data Security Policy, and Architecture Blueprint in JSON and Markdown formats.
"""

from fastapi import APIRouter
from fastapi.responses import PlainTextResponse

from app.data.legal_content import (
    PRIVACY_POLICY_DATA,
    TERMS_AND_CONDITIONS_DATA,
    REFUND_POLICY_DATA,
    DATA_SECURITY_POLICY_DATA,
    BLUEPRINT_DATA
)
from app.schemas.legal import (
    PrivacyPolicyResponse,
    TermsAndConditionsResponse,
    PolicyDocumentResponse,
    LegalBlueprintResponse,
    ComplianceSummaryResponse
)

router = APIRouter()


def _render_sections_markdown(doc: dict) -> str:
    md = [f"# {doc['title']}\n"]
    md.append(
        f"**Company:** {doc['entity_name']} | **Product:** {doc['brand_name']} | "
        f"**Effective Date:** {doc['effective_date']} | **Website:** {doc['website']}\n"
    )
    if "compliance_frameworks" in doc:
        md.append("## Regulatory Compliance Frameworks")
        for f in doc["compliance_frameworks"]:
            md.append(f"- {f}")
        md.append("")
    md.append("---\n")

    for sec in doc["sections"]:
        md.append(f"## {sec['title']}")
        md.append(f"{sec['content']}\n")
        if "subsections" in sec:
            for sub in sec["subsections"]:
                md.append(f"### {sub['title']}")
                if "description" in sub:
                    md.append(f"{sub['description']}\n")
                if "points" in sub:
                    for pt in sub["points"]:
                        md.append(f"- {pt}")
                md.append("")
        if "points" in sec:
            for pt in sec["points"]:
                md.append(f"- {pt}")
            md.append("")
        if "note" in sec:
            md.append(f"{sec['note']}\n")
    return "\n".join(md)


def _generate_terms_markdown() -> str:
    t = TERMS_AND_CONDITIONS_DATA
    md = [f"# {t['title']}\n"]
    md.append(
        f"**Company:** {t['entity_name']} | **Effective Date:** {t['effective_date']} | "
        f"**Governing Law:** {t['governing_law']} | **Website:** {t['website']}\n"
    )
    md.append("---\n")
    for clause in t["clauses"]:
        md.append(f"## {clause['title']}")
        md.append(f"{clause['content']}\n")
        if "subsections" in clause:
            for sub in clause["subsections"]:
                md.append(f"### {sub['title']}")
                md.append(f"{sub['text']}\n")
        if "points" in clause:
            for pt in clause["points"]:
                md.append(f"- {pt}")
            md.append("")
        if "note" in clause:
            md.append(f"{clause['note']}\n")
    return "\n".join(md)


@router.get("/privacy-policy", response_model=PrivacyPolicyResponse)
def get_privacy_policy():
    """Retrieve full structured SirfBill Privacy Policy."""
    return PRIVACY_POLICY_DATA


@router.get("/privacy-policy/markdown", response_class=PlainTextResponse)
def get_privacy_policy_markdown():
    """Retrieve Privacy Policy formatted as clean Markdown for frontend rendering."""
    return _render_sections_markdown(PRIVACY_POLICY_DATA)


@router.get("/terms-and-conditions", response_model=TermsAndConditionsResponse)
def get_terms_and_conditions():
    """Retrieve full structured SirfBill Terms & Conditions."""
    return TERMS_AND_CONDITIONS_DATA


@router.get("/terms-and-conditions/markdown", response_class=PlainTextResponse)
def get_terms_and_conditions_markdown():
    """Retrieve Terms & Conditions formatted as clean Markdown for frontend rendering."""
    return _generate_terms_markdown()


@router.get("/refund-policy", response_model=PolicyDocumentResponse)
def get_refund_policy():
    """Retrieve Universal Refund, Cancellation & Payment Policy."""
    return REFUND_POLICY_DATA


@router.get("/refund-policy/markdown", response_class=PlainTextResponse)
def get_refund_policy_markdown():
    """Retrieve Universal Refund, Cancellation & Payment Policy as Markdown."""
    return _render_sections_markdown(REFUND_POLICY_DATA)


@router.get("/data-security-policy", response_model=PolicyDocumentResponse)
def get_data_security_policy():
    """Retrieve SirfBill Data Security Policy."""
    return DATA_SECURITY_POLICY_DATA


@router.get("/data-security-policy/markdown", response_class=PlainTextResponse)
def get_data_security_policy_markdown():
    """Retrieve SirfBill Data Security Policy as Markdown."""
    return _render_sections_markdown(DATA_SECURITY_POLICY_DATA)


@router.get("/blueprint", response_model=LegalBlueprintResponse)
def get_legal_and_pricing_blueprint():
    """
    Retrieve the comprehensive SirfBill Restaurant Platform:
    Legal, Governance & Subscription Pricing Blueprint document.
    """
    return BLUEPRINT_DATA


@router.get("/compliance-summary", response_model=ComplianceSummaryResponse)
def get_compliance_summary():
    """Get high-level compliance checklist for audit and marketing trust badges."""
    return {
        "entity": "Naiyo24 Private Limited (SirfBill)",
        "dpdpa_compliant": True,
        "gdpr_compliant": True,
        "pci_dss_level": "PCI-DSS Level 1 via RBI-Authorized Aggregators (Razorpay/Paytm/Cashfree)",
        "multi_tenant_isolation": "Row-Level Logical Security with Strict tenant_id Isolation",
        "payment_card_storage": "Zero Card / CVV Storage on Servers or Local Terminals",
        "gst_invoice_retention_years": 7,
        "data_ownership": "100% Owned by Restaurant Merchant; SirfBill acts strictly as Data Processor"
    }
