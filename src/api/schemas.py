from __future__ import annotations

from pydantic import BaseModel, Field

from vn_legal_rag.generation import LegalAnswer


class ChatRequest(BaseModel):
    query: str = Field(
        min_length=1,
        max_length=5000,
    )


class ChatResponse(BaseModel):
    query: str
    normalized_query: str | None

    retrieved_count: int
    reranked_count: int

    selected_document_count: int
    selected_chunk_count: int

    answer: LegalAnswer


class ChunkDetailResponse(BaseModel):
    chunk_id: str
    document_id: int | None = None
    title: str | None = None
    legal_type: str | None = None
    legal_sectors: str | None = None
    issuing_authority: str | None = None
    issuance_date: str | None = None
    article: str | None = None
    clause: str | None = None
    point: str | None = None
    url: str | None = None
    signers: str | None = None
    text: str