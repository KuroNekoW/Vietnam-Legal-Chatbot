from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from api.dependencies import get_chunk_store, get_pipeline
from api.schemas import (
    ChatRequest,
    ChatResponse,
    ChunkDetailResponse,
)
from vn_legal_rag.config import (
    RERANK_TOP_K,
    RETRIEVAL_TOP_K,
)


app = FastAPI(
    title="Vietnam Legal RAG API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://vnlegalchatbot.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {
        "status": "ok",
    }


@app.post(
    "/api/chat",
    response_model=ChatResponse,
)
def chat(request: ChatRequest):
    query = request.query.strip()

    if not query:
        raise HTTPException(
            status_code=400,
            detail="Query must not be empty.",
        )

    try:
        pipeline = get_pipeline()

        result = pipeline.run(
            query=query,
            retrieval_top_k=RETRIEVAL_TOP_K,
            rerank_top_k=RERANK_TOP_K,
            metadata_filters=request.metadata_filters,
        )

        return ChatResponse(
            query=result.query,
            normalized_query=result.normalized_query,
            retrieved_count=result.retrieved_count,
            reranked_count=result.reranked_count,
            selected_document_count=(
                result.final_context.document_count
            ),
            selected_chunk_count=(
                result.final_context.deduplicated_chunk_count
            ),
            answer=result.answer,
        )

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=str(exc),
        ) from exc


@app.get(
    "/api/chunks/{chunk_id}",
    response_model=ChunkDetailResponse,
)
def get_chunk(chunk_id: str):
    clean_id = chunk_id.strip()

    if not clean_id:
        raise HTTPException(
            status_code=400,
            detail="chunk_id must not be empty.",
        )

    chunk_store = get_chunk_store()
    record = chunk_store.get(clean_id)

    if record is None:
        raise HTTPException(
            status_code=404,
            detail=f"Chunk not found: {clean_id}",
        )

    if record.get("text") is None:
        record = {**record, "text": ""}

    return ChunkDetailResponse(**record)
