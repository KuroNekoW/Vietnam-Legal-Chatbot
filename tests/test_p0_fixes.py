from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace

from vn_legal_rag import config
from vn_legal_rag.context import (
    ArticleContext,
    ContextBuilder,
    ContextChunk,
    ContextResult,
    ContextSelector,
    DocumentContext,
)
from vn_legal_rag.generation import AnswerGenerator
from vn_legal_rag.pipeline import LegalRAGPipeline
from vn_legal_rag.query.schema import NormalizedQuery
from vn_legal_rag.retrieval.chunk_store import ChunkStore
from vn_legal_rag.retrieval.reranker import Reranker
from vn_legal_rag.retrieval.retriever import Retriever, RetrievedChunk


def _make_retrieved_chunk(
    *,
    chunk_id: str = "chunk-1",
    document_id: int = 101,
    title: str = "Bộ luật Lao động",
    article: str = "Điều 35. Quyền đơn phương chấm dứt hợp đồng lao động",
    article_no: int = 35,
    clause: str | None = "Khoản 1",
    clause_no: int | None = 1,
    point: str | None = "Điểm a",
    point_no: str | None = "a",
    text: str = "Phải báo trước ít nhất 45 ngày nếu làm việc theo hợp đồng không xác định thời hạn.",
) -> RetrievedChunk:
    return RetrievedChunk(
        chunk_id=chunk_id,
        score=0.91,
        source_query="normalized",
        document_id=document_id,
        article=article,
        article_no=article_no,
        clause=clause,
        clause_no=clause_no,
        point=point,
        point_no=point_no,
        chunk_index=0,
        sub_chunk_index=0,
        start_char=0,
        end_char=len(text),
        title=title,
        legal_type="Luật",
        legal_sectors="Lao động",
        issuing_authority="Quốc hội",
        issuance_date="2019-11-20",
        url="https://example.com/luat-lao-dong",
        signers="Nguyễn Thị Kim Ngân",
        text=text,
        rerank_score=0.95,
    )


def _make_context_chunk(
    *,
    chunk_id: str = "chunk-1",
    document_id: int = 101,
    title: str = "Bộ luật Lao động",
    article: str | None = "Điều 35",
    article_no: int | None = 35,
    clause: str | None = "Khoản 1",
    clause_no: int | None = 1,
    point: str | None = None,
    point_no: str | None = None,
    text: str = "Phải báo trước ít nhất 45 ngày.",
) -> ContextChunk:
    return ContextChunk(
        chunk_id=chunk_id,
        document_id=document_id,
        article=article,
        article_no=article_no,
        clause=clause,
        clause_no=clause_no,
        point=point,
        point_no=point_no,
        chunk_index=0,
        sub_chunk_index=0,
        title=title,
        legal_type="Luật",
        legal_sectors="Lao động",
        issuing_authority="Quốc hội",
        issuance_date="2019-11-20",
        url="https://example.com/doc",
        signers=None,
        text=text,
        rerank_score=0.9,
    )


# =====================================================================
# P0.1: QueryNormalizer called only once & normalized_query propagation
# =====================================================================


def test_p0_1_pipeline_calls_query_normalizer_once_and_propagates_query():
    class CountingNormalizer:
        def __init__(self) -> None:
            self.calls: list[str] = []

        def normalize(self, query: str) -> NormalizedQuery:
            self.calls.append(query)
            return NormalizedQuery(
                normalized_query=(
                    "Người lao động đơn phương chấm dứt hợp đồng lao động "
                    "thì thời hạn báo trước là bao nhiêu ngày?"
                ),
                question_intent="thời hạn báo trước",
                keywords=["đơn phương chấm dứt hợp đồng lao động", "báo trước"],
                constraints=[],
                temporal_constraints=[],
            )

    class FakeEmbeddingModel:
        def encode_query(self, text: str):
            return [0.1, 0.2]

    class FakeVectorStore:
        def search(self, query_vector, limit: int = 10):
            return [
                SimpleNamespace(
                    payload={"chunk_id": "chunk-1"},
                    score=0.9,
                )
            ]

    class FakeChunkStore:
        def get_many(self, chunk_ids):
            return {
                "chunk-1": {
                    "chunk_id": "chunk-1",
                    "document_id": 101,
                    "article": "Điều 35",
                    "article_no": 35,
                    "clause": "Khoản 1",
                    "clause_no": 1,
                    "point": None,
                    "point_no": None,
                    "chunk_index": 0,
                    "sub_chunk_index": 0,
                    "start_char": 0,
                    "end_char": 30,
                    "title": "Bộ luật Lao động",
                    "legal_type": "Luật",
                    "legal_sectors": "Lao động",
                    "issuing_authority": "Quốc hội",
                    "issuance_date": "2019-11-20",
                    "url": "https://example.com/doc",
                    "signers": None,
                    "text": "Phải báo trước ít nhất 45 ngày.",
                }
            }

    class SpyReranker:
        def __init__(self) -> None:
            self.queries: list[str] = []

        def rerank(self, query: str, chunks, top_k: int | None = None):
            self.queries.append(query)
            for chunk in chunks:
                chunk.rerank_score = 0.95
            return chunks[:top_k] if top_k else chunks

    class SpySelector(ContextSelector):
        def __init__(self) -> None:
            super().__init__()
            self.queries: list[str] = []

        def select(self, query: str, context: ContextResult) -> ContextResult:
            self.queries.append(query)
            return super().select(query=query, context=context)

    class FakeLLM:
        def generate(self, **kwargs):
            return {
                "answer": "Phải báo trước ít nhất 45 ngày.",
                "citations": [
                    {
                        "chunk_id": "chunk-1",
                        "document_id": 101,
                        "title": "Bộ luật Lao động",
                        "article": "Điều 35",
                        "clause": "Khoản 1",
                        "point": None,
                        "issuance_date": "2019-11-20",
                    }
                ],
                "insufficient_evidence": False,
                "note": None,
            }

    normalizer = CountingNormalizer()
    retriever = Retriever(
        embedding_model=FakeEmbeddingModel(),
        vector_store=FakeVectorStore(),
        chunk_store=FakeChunkStore(),
        query_normalizer=normalizer,
    )
    reranker = SpyReranker()
    selector = SpySelector()

    pipeline = LegalRAGPipeline(
        embedding_model=FakeEmbeddingModel(),
        vector_store=FakeVectorStore(),
        chunk_store=FakeChunkStore(),
        query_normalizer=normalizer,
        retriever=retriever,
        reranker=reranker,
        context_builder=ContextBuilder(),
        context_selector=selector,
        answer_generator=AnswerGenerator(llm=FakeLLM()),
    )

    result = pipeline.run("nghỉ việc báo trước mấy ngày?")

    assert len(normalizer.calls) == 1
    assert result.normalized_query is not None
    assert reranker.queries == [result.normalized_query]
    assert "nghỉ việc báo trước mấy ngày?" in selector.queries[0]
    assert result.normalized_query in selector.queries[0]
    assert len(result.answer.citations) == 1
    assert result.answer.citations[0].chunk_id == "chunk-1"


def test_p0_1_retriever_skips_normalizer_when_pre_normalized_supplied():
    class FailingNormalizer:
        def normalize(self, query: str):
            raise AssertionError("Should not normalize twice")

    searched_queries: list[str] = []

    class FakeEmbeddingModel:
        def encode_query(self, text: str):
            searched_queries.append(text)
            return [0.1, 0.2]

    class FakeVectorStore:
        def search(self, query_vector, limit: int = 10):
            return []

    class FakeChunkStore:
        def get_many(self, chunk_ids):
            return {}

    retriever = Retriever(
        embedding_model=FakeEmbeddingModel(),
        vector_store=FakeVectorStore(),
        chunk_store=FakeChunkStore(),
        query_normalizer=FailingNormalizer(),
    )

    pre_normalized = NormalizedQuery(
        normalized_query="Thời hạn báo trước khi đơn phương chấm dứt hợp đồng lao động",
        question_intent="thời hạn báo trước",
        keywords=["báo trước"],
        constraints=["hợp đồng không xác định thời hạn"],
        temporal_constraints=["2019"],
    )

    results = retriever.retrieve(
        query="nghỉ việc báo trước mấy ngày",
        normalized_query=pre_normalized,
    )

    assert results == []
    assert any("Thời hạn báo trước" in q for q in searched_queries)
    # Original NormalizedQuery instance must not be mutated.
    assert "2019" not in pre_normalized.normalized_query


# =====================================================================
# P0.2: Context rendering of document_id/chunk_id & Citation Verifier
# =====================================================================


def test_p0_2_context_renders_document_id_and_chunk_id():
    chunk = _make_context_chunk(
        chunk_id="doc101-art35-c1",
        document_id=101,
        article="Điều 35",
        clause="Khoản 1",
        text="Người lao động có quyền đơn phương chấm dứt hợp đồng.",
    )
    doc = DocumentContext(
        document_id=101,
        title="Bộ luật Lao động",
        legal_type="Luật",
        legal_sectors="Lao động",
        issuing_authority="Quốc hội",
        issuance_date="2019-11-20",
        url=None,
        signers=None,
        articles=[
            ArticleContext(
                article_key="(35, 'dieu 35')",
                article="Điều 35",
                article_no=35,
                chunks=[chunk],
            )
        ],
    )
    rendered = ContextResult(
        documents=[doc],
        input_chunk_count=1,
        deduplicated_chunk_count=1,
        document_count=1,
    ).rendered_text

    assert "Mã văn bản (document_id): 101" in rendered
    assert "[chunk_id: doc101-art35-c1]" in rendered


def test_p0_2_citation_verifier_grounds_valid_and_drops_fabricated():
    chunk_a = _make_context_chunk(
        chunk_id="real-chunk-a",
        document_id=101,
        title="Bộ luật Lao động 2019",
        article="Điều 35",
        clause="Khoản 1",
        point=None,
        text="Báo trước 45 ngày.",
    )
    chunk_b = _make_context_chunk(
        chunk_id="real-chunk-b",
        document_id=202,
        title="Nghị định 145/2020/NĐ-CP",
        article="Điều 7",
        clause="Khoản 2",
        point="Điểm a",
        text="Quy định chi tiết.",
    )
    context = ContextResult(
        documents=[
            DocumentContext(
                document_id=101,
                title="Bộ luật Lao động 2019",
                legal_type="Luật",
                legal_sectors=None,
                issuing_authority=None,
                issuance_date="2019-11-20",
                url=None,
                signers=None,
                articles=[
                    ArticleContext(
                        article_key="35",
                        article="Điều 35",
                        article_no=35,
                        chunks=[chunk_a],
                    )
                ],
            ),
            DocumentContext(
                document_id=202,
                title="Nghị định 145/2020/NĐ-CP",
                legal_type="Nghị định",
                legal_sectors=None,
                issuing_authority=None,
                issuance_date="2020-12-14",
                url=None,
                signers=None,
                articles=[
                    ArticleContext(
                        article_key="7",
                        article="Điều 7",
                        article_no=7,
                        chunks=[chunk_b],
                    )
                ],
            ),
        ],
        input_chunk_count=2,
        deduplicated_chunk_count=2,
        document_count=2,
    )

    class FakeLLM:
        def generate(self, **kwargs):
            return {
                "answer": "Người lao động báo trước ít nhất 45 ngày.",
                "citations": [
                    # Valid chunk_id, but LLM put wrong document_id & hallucinated point.
                    {
                        "chunk_id": "real-chunk-a",
                        "document_id": 999999,
                        "title": "Sai tên",
                        "article": "Điều 999",
                        "clause": "Khoản 9",
                        "point": "Điểm bịa",
                        "issuance_date": "1900-01-01",
                    },
                    # Unambiguous metadata fallback without chunk_id.
                    {
                        "chunk_id": None,
                        "document_id": 202,
                        "title": "Nghị định 145/2020/NĐ-CP",
                        "article": "Điều 7",
                        "clause": "Khoản 2",
                        "point": "Điểm a",
                        "issuance_date": None,
                    },
                    # Fabricated chunk_id that does not exist in context.
                    {
                        "chunk_id": "fake-chunk-xyz",
                        "document_id": 999,
                        "title": "Văn bản bịa",
                        "article": "Điều 1",
                        "clause": None,
                        "point": None,
                        "issuance_date": None,
                    },
                ],
                "insufficient_evidence": False,
                "note": None,
            }

    answer = AnswerGenerator(llm=FakeLLM()).generate(
        query="Báo trước bao nhiêu ngày?",
        context=context,
    )

    assert len(answer.citations) == 2

    first = answer.citations[0]
    assert first.chunk_id == "real-chunk-a"
    assert first.document_id == 101
    assert first.title == "Bộ luật Lao động 2019"
    assert first.article == "Điều 35"
    assert first.clause == "Khoản 1"
    assert first.point is None

    second = answer.citations[1]
    assert second.chunk_id == "real-chunk-b"
    assert second.document_id == 202
    assert second.point == "Điểm a"

    assert answer.note is not None
    assert "Đã loại bỏ 1 trích dẫn" in answer.note


def test_p0_2_citation_verifier_checks_raw_string_chunk_tags():
    class FakeLLM:
        def generate(self, **kwargs):
            return {
                "answer": "Trả lời test.",
                "citations": [
                    {
                        "chunk_id": "tag-valid",
                        "document_id": 1,
                        "title": "Luật A",
                        "article": "Điều 1",
                        "clause": None,
                        "point": None,
                        "issuance_date": None,
                    },
                    {
                        "chunk_id": "tag-fake",
                        "document_id": 2,
                        "title": "Luật B",
                        "article": "Điều 2",
                        "clause": None,
                        "point": None,
                        "issuance_date": None,
                    },
                ],
                "insufficient_evidence": False,
                "note": None,
            }

    raw_context = (
        "[VĂN BẢN]\n"
        "Mã văn bản (document_id): 1\n"
        "[chunk_id: tag-valid]\n"
        "Nội dung điều luật."
    )

    answer = AnswerGenerator(llm=FakeLLM()).generate(
        query="Câu hỏi test?",
        context=raw_context,
    )

    assert [c.chunk_id for c in answer.citations] == ["tag-valid"]
    assert answer.note is not None
    assert "Đã loại bỏ 1 trích dẫn" in answer.note


# =====================================================================
# P0.3: Reranker hierarchy formatting
# =====================================================================


def test_p0_3_rerank_text_includes_hierarchy_and_title():
    chunk = _make_retrieved_chunk(
        title="Nghị định 145/2020/NĐ-CP",
        article="Điều 7. Thời hạn báo trước",
        clause="Khoản 2",
        point="Điểm a",
        text="Ít nhất 120 ngày đối với hợp đồng không xác định thời hạn.",
    )

    rerank_text = Reranker.build_rerank_text(chunk)

    assert "Văn bản: Nghị định 145/2020/NĐ-CP" in rerank_text
    assert "Điều 7. Thời hạn báo trước" in rerank_text
    assert "Khoản 2" in rerank_text
    assert "Điểm a" in rerank_text
    assert rerank_text.endswith(chunk.text)


# =====================================================================
# P0.4: ChunkStore thread safety & centralized config
# =====================================================================


def test_p0_4_chunk_store_concurrent_reads(tmp_path: Path):
    db_path = tmp_path / "chunks.db"
    store = ChunkStore(db_path)

    sample_chunks = [
        {
            "chunk_id": f"c-{idx}",
            "document_id": 100 + idx,
            "article": f"Điều {idx}",
            "article_no": idx,
            "clause": "Khoản 1",
            "clause_no": 1,
            "point": None,
            "point_no": None,
            "chunk_index": idx,
            "sub_chunk_index": 0,
            "start_char": 0,
            "end_char": 20,
            "title": "Luật mẫu",
            "legal_type": "Luật",
            "legal_sectors": "Dân sự",
            "issuing_authority": "Quốc hội",
            "issuance_date": "2020-01-01",
            "url": "https://example.com",
            "signers": None,
            "text": f"Nội dung điều {idx}",
        }
        for idx in range(20)
    ]
    store._insert_batch(sample_chunks)

    def worker(idx: int) -> tuple[str | None, int]:
        record = store.get(f"c-{idx % 20}")
        many = store.get_many([f"c-{idx % 20}", f"c-{(idx + 1) % 20}"])
        return (record["chunk_id"] if record else None, len(many))

    try:
        with ThreadPoolExecutor(max_workers=8) as executor:
            outputs = list(executor.map(worker, range(64)))

        assert store.count == 20
        assert all(cid is not None and count == 2 for cid, count in outputs)
    finally:
        store.close()


def test_p0_4_centralized_config_exports():
    assert isinstance(config.QDRANT_HOST, str) and config.QDRANT_HOST
    assert isinstance(config.QDRANT_PORT, int) and config.QDRANT_PORT > 0
    assert isinstance(config.QDRANT_COLLECTION, str) and config.QDRANT_COLLECTION
    assert config.RETRIEVAL_TOP_K > 0
    assert config.RERANK_TOP_K > 0
    assert config.ANSWER_MAX_TOKENS > 0
    assert config.SELECTOR_MAX_DOCUMENTS > 0
    assert config.SELECTOR_MAX_CHUNKS > 0
    assert config.SELECTOR_MAX_CHUNKS_PER_DOCUMENT > 0


# =====================================================================
# P0.5: Source Viewer endpoint & clean frontend example questions
# =====================================================================


def test_p0_5_get_chunk_endpoint(tmp_path: Path, monkeypatch):
    import pytest
    from fastapi import HTTPException

    import api.main as api_main
    from api.schemas import ChunkDetailResponse

    db_path = tmp_path / "api_chunks.db"
    store = ChunkStore(db_path)
    store._insert_batch(
        [
            {
                "chunk_id": "chunk-api-1",
                "document_id": 555,
                "article": "Điều 36",
                "article_no": 36,
                "clause": "Khoản 1",
                "clause_no": 1,
                "point": None,
                "point_no": None,
                "chunk_index": 0,
                "sub_chunk_index": 0,
                "start_char": 0,
                "end_char": 18,
                "title": "Bộ luật Lao động 2019",
                "legal_type": "Luật",
                "legal_sectors": "Lao động",
                "issuing_authority": "Quốc hội",
                "issuance_date": "2019-11-20",
                "url": "https://example.com/bll",
                "signers": None,
                "text": "Nội dung gốc Điều 36.",
            }
        ]
    )

    monkeypatch.setattr(api_main, "get_chunk_store", lambda: store)

    try:
        route_paths = {route.path for route in api_main.app.routes}
        assert "/api/chunks/{chunk_id}" in route_paths

        found = api_main.get_chunk("chunk-api-1")
        assert isinstance(found, ChunkDetailResponse)
        assert found.chunk_id == "chunk-api-1"
        assert found.document_id == 555
        assert found.text == "Nội dung gốc Điều 36."

        with pytest.raises(HTTPException) as missing_exc:
            api_main.get_chunk("nonexistent-id")
        assert missing_exc.value.status_code == 404

        with pytest.raises(HTTPException) as blank_exc:
            api_main.get_chunk("   ")
        assert blank_exc.value.status_code == 400
    finally:
        store.close()


def test_p0_5_frontend_example_questions_cleaned():
    chat_tsx = (
        Path(__file__).resolve().parents[1]
        / "frontend"
        / "components"
        / "Chat.tsx"
    ).read_text(encoding="utf-8")

    assert "Goi y gi gio" not in chat_tsx
    assert "EXAMPLE_QUESTIONS" in chat_tsx
