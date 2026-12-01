"""Pydantic schemas for Legal and Compliance documents."""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel


class PolicySubsection(BaseModel):
    title: str
    points: Optional[List[str]] = None
    description: Optional[str] = None


class PolicySection(BaseModel):
    id: str
    title: str
    content: str
    subsections: Optional[List[PolicySubsection]] = None
    points: Optional[List[str]] = None
    note: Optional[str] = None


class PrivacyPolicyResponse(BaseModel):
    title: str
    entity_name: str
    brand_name: str
    effective_date: str
    last_updated: str
    website: str
    version: str
    compliance_frameworks: List[str]
    sections: List[PolicySection]


class TermsClauseSubsection(BaseModel):
    title: str
    text: str


class TermsClause(BaseModel):
    clause_number: str
    title: str
    content: str
    subsections: Optional[List[TermsClauseSubsection]] = None
    points: Optional[List[str]] = None
    note: Optional[str] = None


class TermsAndConditionsResponse(BaseModel):
    title: str
    entity_name: str
    brand_name: str
    effective_date: str
    last_updated: str
    website: str
    version: str
    governing_law: str
    clauses: List[TermsClause]


class PolicyDocumentResponse(BaseModel):
    title: str
    entity_name: str
    brand_name: str
    effective_date: str
    last_updated: str
    website: str
    version: str
    sections: List[PolicySection]


class LegalBlueprintResponse(BaseModel):
    title: str
    notice: str
    sections: Dict[str, Any]


class ComplianceSummaryResponse(BaseModel):
    entity: str
    dpdpa_compliant: bool
    gdpr_compliant: bool
    pci_dss_level: str
    multi_tenant_isolation: str
    payment_card_storage: str
    gst_invoice_retention_years: int
    data_ownership: str
