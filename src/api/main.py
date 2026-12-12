from __future__ import annotations

import json
import logging
import queue
import threading

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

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
from vn_legal_rag.guardrails import GuardrailViolation, inspect_query
from api.logging_config import configure_logging
from api.security import enforce_request_access

configure_logging()
logger = logging.getLogger("vn_legal_rag.api")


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
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {
        "status": "ok",
    }


def _prepare_query(request: ChatRequest, http_request: Request, api_key: str | None) -> tuple[str, list[str]]:
    enforce_request_access(http_request, api_key)
    try:
        inspection = inspect_query(request.query)
    except GuardrailViolation as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return inspection.query, list(inspection.redacted_types)


def _to_chat_response(result, redacted_pii: list[str]) -> ChatResponse:
    return ChatResponse(
        query=result.query,
        normalized_query=result.normalized_query,
        retrieved_count=result.retrieved_count,
        reranked_count=result.reranked_count,
        selected_document_count=result.final_context.document_count,
        selected_chunk_count=result.final_context.deduplicated_chunk_count,
        answer=result.answer,
        latency_ms=result.latency_ms or {},
        token_usage=result.token_usage,
        redacted_pii=redacted_pii,
    )


@app.post(
    "/api/chat",
    response_model=ChatResponse,
)
def chat(request: ChatRequest, http_request: Request, x_api_key: str | None = Header(default=None)):
    query, redacted_pii = _prepare_query(request, http_request, x_api_key)

    try:
        pipeline = get_pipeline()

        result = pipeline.run(
            query=query,
            retrieval_top_k=RETRIEVAL_TOP_K,
            rerank_top_k=RERANK_TOP_K,
            metadata_filters=request.metadata_filters,
        )

        logger.info("chat_completed", extra={"fields": {
            "http_status": 200,
            "retrieved_count": result.retrieved_count,
            "latency_ms": result.latency_ms,
            "redacted_pii_types": redacted_pii,
        }})
        return _to_chat_response(result, redacted_pii)

    except Exception as exc:
        logger.exception("chat_failed")
        raise HTTPException(
            status_code=500,
            detail="Không thể xử lý câu hỏi lúc này.",
        ) from exc


@app.post("/api/chat/stream")
def chat_stream(
    request: ChatRequest,
    http_request: Request,
    x_api_key: str | None = Header(default=None),
):
    query, redacted_pii = _prepare_query(request, http_request, x_api_key)
    events: queue.Queue[tuple[str, dict] | None] = queue.Queue()

    def run_pipeline() -> None:
        try:
            events.put(("progress", {"stage": "initializing"}))
            pipeline = get_pipeline()
            result = pipeline.run(
                query=query,
                retrieval_top_k=RETRIEVAL_TOP_K,
                rerank_top_k=RERANK_TOP_K,
                metadata_filters=request.metadata_filters,
                progress_callback=lambda stage: events.put(("progress", {"stage": stage})),
            )
            logger.info("chat_stream_completed", extra={"fields": {
                "http_status": 200,
                "retrieved_count": result.retrieved_count,
                "latency_ms": result.latency_ms,
                "redacted_pii_types": redacted_pii,
            }})
            events.put(("result", _to_chat_response(result, redacted_pii).model_dump(mode="json")))
        except Exception as exc:
            logger.exception("chat_stream_failed")
            events.put(("error", {"detail": "Không thể xử lý câu hỏi lúc này."}))
        finally:
            events.put(None)

    def event_stream():
        worker = threading.Thread(target=run_pipeline, daemon=True)
        worker.start()
        while True:
            try:
                item = events.get(timeout=15)
            except queue.Empty:
                yield ": keep-alive\n\n"
                continue
            if item is None:
                break
            event, data = item
            yield f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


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
