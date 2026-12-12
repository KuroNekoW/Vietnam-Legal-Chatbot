from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import time
from typing import Callable

from vn_legal_rag.context import (
    ContextBuilder,
    ContextResult,
    ContextSelector,
)
from vn_legal_rag.embedding.model import EmbeddingModel
from vn_legal_rag.generation import AnswerGenerator, LegalAnswer
from vn_legal_rag.llm.llama_cpp import LocalLLM
from vn_legal_rag.retrieval import (
    ChunkStore,
    QdrantStore,
    Reranker,
    Retriever,
)

# Đổi import này thành path hiện tại của QueryNormalizer
# nếu package query của bạn có tên khác.
from vn_legal_rag.query.normalizer import QueryNormalizer
from vn_legal_rag.guardrails import enforce_output_guardrails


@dataclass
class RAGPipelineResult:
    """
    Full result of one RAG request.
    """

    query: str
    normalized_query: str | None

    retrieved_count: int
    reranked_count: int

    context_before_selection: ContextResult
    final_context: ContextResult

    answer: LegalAnswer
    latency_ms: dict[str, float] | None = None
    token_usage: dict | None = None
    retrieved_chunk_ids: list[str] | None = None


class LegalRAGPipeline:
    """
    Orchestrates the complete Vietnamese legal RAG pipeline.
    """

    def __init__(
        self,
        *,
        embedding_model: EmbeddingModel,
        vector_store: QdrantStore,
        chunk_store: ChunkStore,
        query_normalizer: QueryNormalizer | None,
        retriever: Retriever,
        reranker: Reranker,
        context_builder: ContextBuilder,
        context_selector: ContextSelector,
        answer_generator: AnswerGenerator,
    ) -> None:
        self.embedding_model = embedding_model
        self.vector_store = vector_store
        self.chunk_store = chunk_store

        self.query_normalizer = query_normalizer
        self.retriever = retriever
        self.reranker = reranker

        self.context_builder = context_builder
        self.context_selector = context_selector

        self.answer_generator = answer_generator

    def run(
        self,
        query: str,
        *,
        retrieval_top_k: int = 30,
        rerank_top_k: int = 10,
        metadata_filters: dict | None = None,
        progress_callback: Callable[[str], None] | None = None,
    ) -> RAGPipelineResult:
        """
        Run the complete RAG pipeline.
        """
        if not query or not query.strip():
            raise ValueError(
                "query must not be empty"
            )

        query = query.strip()
        request_started = time.perf_counter()
        latency_ms: dict[str, float] = {}

        def stage(name: str) -> float:
            if progress_callback is not None:
                progress_callback(name)
            return time.perf_counter()

        def elapsed(name: str, started: float) -> None:
            latency_ms[name] = round((time.perf_counter() - started) * 1000, 2)

        # ============================================================
        # 1. QUERY NORMALIZATION
        # ============================================================

        normalized_obj = None
        normalized_query_text: str | None = None

        phase_started = stage("normalizing")
        if self.query_normalizer is not None:
            try:
                normalized_obj = self.query_normalizer.normalize(
                    query
                )
                normalized_query_text = (
                    normalized_obj.normalized_query
                )
            except Exception as exc:
                print(
                    f"[Pipeline] Query normalization failed: {exc}"
                )
        elapsed("normalize", phase_started)

        # ============================================================
        # 2. RETRIEVAL
        # ============================================================

        phase_started = stage("retrieving")
        if normalized_obj is not None:
            retrieval_options = {}
            if metadata_filters:
                retrieval_options["metadata_filters"] = metadata_filters
            retrieved = self.retriever.retrieve(
                query=query,
                top_k=retrieval_top_k,
                normalized_query=normalized_obj,
                **retrieval_options,
            )
        else:
            retrieval_options = {}
            if metadata_filters:
                retrieval_options["metadata_filters"] = metadata_filters
            retrieved = self.retriever.retrieve(
                query=query,
                top_k=retrieval_top_k,
                **retrieval_options,
            )
        elapsed("retrieval", phase_started)
        latency_ms.update(getattr(self.retriever, "last_latency_ms", {}))

        if not retrieved:
            empty_context = ContextResult(
                documents=[],
                input_chunk_count=0,
                deduplicated_chunk_count=0,
                document_count=0,
            )

            phase_started = stage("generating")
            answer = self.answer_generator.generate(
                query=query,
                context=empty_context,
            )
            answer = enforce_output_guardrails(answer, set())
            elapsed("generate", phase_started)
            latency_ms["total"] = round((time.perf_counter() - request_started) * 1000, 2)
            if progress_callback is not None:
                progress_callback("done")

            return RAGPipelineResult(
                query=query,
                normalized_query=normalized_query_text,
                retrieved_count=0,
                reranked_count=0,
                context_before_selection=empty_context,
                final_context=empty_context,
                answer=answer,
                latency_ms=latency_ms,
                token_usage=getattr(self.answer_generator.llm, "last_usage", None),
                retrieved_chunk_ids=[],
            )

        # ============================================================
        # 3. RERANK
        # ============================================================

        effective_query = (
            normalized_query_text.strip()
            if normalized_query_text and normalized_query_text.strip()
            else query
        )

        phase_started = stage("reranking")
        reranked = self.reranker.rerank(
            query=effective_query,
            chunks=retrieved,
            top_k=rerank_top_k,
        )
        elapsed("rerank", phase_started)

        # ============================================================
        # 4. CONTEXT BUILDER
        # ============================================================

        phase_started = stage("building_context")
        context = self.context_builder.build(
            reranked
        )
        elapsed("context_build", phase_started)

        # ============================================================
        # 5. CONTEXT SELECTOR
        # ============================================================

        selector_query = (
            f"{query} {effective_query}"
            if effective_query.casefold() != query.casefold()
            else query
        )

        phase_started = stage("selecting_context")
        selected_context = self.context_selector.select(
            query=selector_query,
            context=context,
        )
        elapsed("context_select", phase_started)

        # ============================================================
        # 6. ANSWER GENERATION
        # ============================================================

        phase_started = stage("generating")
        answer = self.answer_generator.generate(
            query=query,
            context=selected_context,
        )
        answer = enforce_output_guardrails(
            answer,
            {chunk.chunk_id for chunk in selected_context.iter_chunks()},
        )
        elapsed("generate", phase_started)
        latency_ms["total"] = round((time.perf_counter() - request_started) * 1000, 2)
        if progress_callback is not None:
            progress_callback("done")

        return RAGPipelineResult(
            query=query,
            normalized_query=normalized_query_text,
            retrieved_count=len(retrieved),
            reranked_count=len(reranked),
            context_before_selection=context,
            final_context=selected_context,
            answer=answer,
            latency_ms=latency_ms,
            token_usage=getattr(self.answer_generator.llm, "last_usage", None),
            retrieved_chunk_ids=[chunk.chunk_id for chunk in retrieved],
        )
