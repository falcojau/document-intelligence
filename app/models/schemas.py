from typing import Literal, Union
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
import uuid

class FileType(str, Enum):
    PDF = "pdf"
    DOCX = "docx"

class DocumentType(str, Enum):
    CONTRACT = "contract"
    CV = "cv"
    RESUME = "resume"
    INVOICE = "invoice"
    REPORT = "report"
    UNKNOWN = "unknown"

class DocumentReceived(BaseModel):
    text: str
    file_name: str
    file_type: FileType
    char_count: int

class OrchestratorResult(BaseModel):
    document_type: DocumentType
    language: str
    estimated_complexity: int = Field(ge=1, le=10)
    agents_to_activate: list[str]
    reasoning: str

class ContractData(BaseModel):
    parties: list[str]
    start_date: str | None
    end_date: str | None
    total_value: float | None
    currency: str | None
    key_obligations: list[str]

class InvoiceData(BaseModel):
    vendor: str | None
    client: str | None
    invoice_number: str | None
    issue_date: str | None
    due_date: str | None
    items: list[str]
    total_amount: float | None
    currency: str | None
    tax: float | None

class CVData(BaseModel):
    candidate_name: str | None
    email: str | None
    phone: str | None
    location: str | None
    skills: list[str]
    experience_years: int | None
    education: list[str]
    languages: list[str]
    summary: str | None

class AnalysisResponse(BaseModel):
    document_id: str
    processed_at: datetime
    processing_time_seconds: float
    document: DocumentReceived
    orchestrator: OrchestratorResult
    extracted_data: Union[ContractData, InvoiceData, CVData]
    risk_analysis: RiskAnalysis
    action_plan: ActionPlan

class RiskAnalysis(BaseModel):
    risk_level: Literal["low", "medium", "high", "critical"]
    risk_factors: list[str]
    missing_clauses: list[str]
    score: int = Field(ge=1, le=10)

class ActionPlan(BaseModel):
    recommended_action: Literal["sign", "review", "reject", "negotiate"]
    priority_items: list[str]
    estimated_review_time_hours: float
    summary: str