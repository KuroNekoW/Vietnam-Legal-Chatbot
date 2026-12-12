from __future__ import annotations

from pydantic import BaseModel, Field, field_validator

from vn_legal_rag.generation import LegalAnswer


class ChatRequest(BaseModel):
    query: str = Field(
        min_length=1,
        max_length=5000,
    )
    metadata_filters: dict[str, str | list[str]] | None = None

    @field_validator("metadata_filters")
    @classmethod
    def validate_metadata_filters(cls, value):
        if value is None:
            return value
        allowed = {"legal_type", "legal_sectors", "legal_status"}
        unknown = set(value) - allowed
        if unknown:
            raise ValueError(f"Unsupported metadata filters: {sorted(unknown)}")
        for key, item in value.items():
            values = item if isinstance(item, list) else [item]
            if not values or any(not isinstance(entry, str) or not entry.strip() for entry in values):
                raise ValueError(f"Metadata filter '{key}' must contain non-empty strings")
        return value


class ChatResponse(BaseModel):
    query: str
    normalized_query: str | None

    retrieved_count: int
    reranked_count: int

    selected_document_count: int
    selected_chunk_count: int

    answer: LegalAnswer
    latency_ms: dict[str, float] = Field(default_factory=dict)
    token_usage: dict | None = None
    redacted_pii: list[str] = Field(default_factory=list)


class ChunkDetailResponse(BaseModel):
    chunk_id: str
    document_id: int | None = None
    title: str | None = None
    legal_type: str | None = None
    legal_sectors: str | None = None
    issuing_authority: str | None = None
    issuance_date: str | None = None
    effective_date: str | None = None
    expiry_date: str | None = None
    legal_status: str | None = None
    article: str | None = None
    clause: str | None = None
    point: str | None = None
    url: str | None = None
    signers: str | None = None
    text: str
