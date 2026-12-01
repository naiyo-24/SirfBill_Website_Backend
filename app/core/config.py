"""Application Configuration Settings for SirfBill Website Backend."""

from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    PROJECT_NAME: str = "SirfBill Website API"
    COMPANY_NAME: str = "Naiyo24 Pvt. Ltd."
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    
    # CORS Origins (Allow frontend website apps)
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8000",
        "https://sirfbill.com",
        "https://www.sirfbill.com",
        "*"
    ]
    
    # GST / Tax Settings (Indian SaaS Regulations)
    DEFAULT_GST_RATE: float = 18.00  # 18% standard SaaS GST in India
    CGST_RATE: float = 9.00
    SGST_RATE: float = 9.00
    IGST_RATE: float = 18.00
    
    # Support & Contact
    SUPPORT_EMAIL: str = "support@sirfbill.com"
    LEGAL_EMAIL: str = "legal@sirfbill.com"
    SALES_PHONE: str = "+91 98765 43210"
    OFFICE_ADDRESS: str = "Naiyo24 Pvt. Ltd., Tech Park, Bangalore, Karnataka - 560100, India"

    # SMTP Email Settings (Gmail SMTP by default)
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    SMTP_USER: str = ""
    SMTP_PASSWORD: str = ""
    SMTP_FROM_EMAIL: str = "services.naiyo@gmail.com"
    ACCOUNT_DELETION_RECEIVER_EMAIL: str = "services.naiyo@gmail.com"
    CONTACT_RECEIVER_EMAIL: str = "services.naiyo@gmail.com"


settings = Settings()
