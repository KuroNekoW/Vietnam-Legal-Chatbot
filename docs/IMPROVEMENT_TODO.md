# Đối chiếu Kiến thức Slide (Buổi 1–7) & To-Do List Cải Tiến Project

Tài liệu này đối chiếu toàn bộ nội dung từ 7 bộ slide trong `docs/slide/` với hiện trạng thực tế của project **Vietnam Legal RAG** (dựa trên `README.md` và mã nguồn trong `src/`, `scripts/`, `frontend/`, `tests/`, `data/`).

---

## Phần 1: Bảng Đối Chiếu Mức Độ Đáp Ứng Theo Từng Buổi Học

| Buổi | Chủ đề trọng tâm trong Slide | Mức độ đáp ứng | Những gì Project ĐÃ làm được | Khoảng trống / Vấn đề thực tế trong Code |
| :--- | :--- | :---: | :--- | :--- |
| **Buổi 1** | Tổng quan AI Engineering, Đề tài ứng dụng NLP, 7 kỹ thuật cốt lõi | **Khá tốt (Nền tảng)** | - Đúng hướng *Xây dựng ứng dụng — Tư vấn hỗ trợ pháp luật* (Slide 11).<br>- Đủ 3 tầng: Application (Next.js UI, Prompt, RAG), Model (Local Qwen3-4B GGUF, E5, Reranker), Infra (Docker Qdrant, SQLite).<br>- Tách module rõ ràng (`pipeline.py`, `api/`, `retrieval/`, `context/`, `generation/`). | - Thiếu quy trình đánh giá (Evaluation) tự động.<br>- Thiếu Guardrails & Monitoring/Observability.<br>- Thiếu tính năng Agent/Multi-turn. |
| **Buổi 2** | Foundation Models, LLM, SLM, Quantization, ML System Design | **Tốt** | - Dùng SLM chạy local (`Qwen3-4B-Q4_K_M.gguf` quantized INT4) qua `llama-cpp-python` (`LocalLLM`), kiểm soát dữ liệu tại chỗ, hỗ trợ GPU CUDA.<br>- Hiểu rõ giới hạn LLM (hallucination, knowledge cutoff) nên ép trả về `insufficient_evidence` và dựa trên RAG. | - Chưa có benchmark đo độ trễ từng khâu (latency/throughput), token budget thực tế.<br>- Chưa có cơ chế fallback/retry khi Qwen3-4B sinh JSON lỗi hoặc chạm `max_tokens`.<br>- `config.py` thiếu một số cấu hình dùng chung (vd `QDRANT_HOST/PORT`, `LLM_MAX_TOKENS` bị ghi đè `768` trong `api/dependencies.py` khác `512` trong `run_rag.py`). |
| **Buổi 3** | RAG & RAG 2.0 (Chunking, Embedding, Vector DB, Reranking, Pre-Prod Eval) | **Tốt ở lõi, thiếu Hybrid & Eval** | - **Chunking theo cấu trúc luật**: `LegalSplitter` → `ClauseSplitter` → `PointSplitter` → `LengthSplitter` (`chunk_size=1000`, `overlap=200`), deterministic `chunk_id`.<br>- **Contextual Embedding**: `IndexBuilder.build_embedding_text()` ghép `article + clause + point + text`.<br>- **Vector DB + Text Store tách biệt**: Qdrant (HNSW, cosine) + SQLite `ChunkStore`.<br>- **Query Rewriting & Multi-query**: `QueryNormalizer` + `Retriever` tạo `original`, `normalized`, `normalized_enriched`.<br>- **Reranking**: `AITeamVN/Vietnamese_Reranker` + deduplicate thông minh.<br>- **Context Pruning**: `ContextBuilder` + `ContextSelector` (rerank 70%, lexical 15%, recency 5%, special-case 10%). | - **Chưa có Hybrid Search (Dense + Sparse/BM25 + RRF)**: trong ngành luật rất cần khớp chính xác số điều, số văn bản, thuật ngữ hiếm (`Điều 37`, `Nghị định 145/2020`).<br>- **Bug hiệu năng nghiêm trọng**: `QueryNormalizer.normalize()` bị gọi **2 lần** cho mỗi request (1 lần trong `LegalRAGPipeline.run()`, 1 lần nữa trong `Retriever.retrieve()`).<br>- **Reranker mất ngữ cảnh phân cấp**: `Reranker.rerank()` chỉ đưa `[query, chunk.text]`, thiếu `title`, `article`, `clause`, `point`.<br>- **Chưa kiểm soát token limit embedding**: `LengthSplitter` cắt theo 1000 ký tự, cộng thêm prefix `article/clause/point` có thể vượt 512 tokens của `multilingual-e5-base`.<br>- **Chưa có Pre-Prod Eval & Safety Testing** (7 nhóm kịch bản, Recall@K, MRR, NDCG, Faithfulness, Negative Rejection, OOD, PII/Injection). |
| **Buổi 4** | Prompt Engineering (Role, Format, CoT, ThoT, S2A, Few-shot, Prompt Versioning) | **Trung bình – Khá** | - Có Role, Directive, Constraint rõ ràng và Output Schema ép JSON (`LegalAnswer`, `NormalizedQuery`).<br>- Áp dụng tốt ý tưởng **S2A** (lọc nhiễu câu hỏi đời thường thành `NormalizedQuery` kèm `constraints`/`temporal_constraints`).<br>- Có negative rules trong `generation/prompt.py`. | - **Lỗi logic nghiêm trọng ở Citation Prompt**: `generation/prompt.py` ép LLM trích đúng `chunk_id` và `document_id` có trong `CONTEXT`, nhưng `ContextResult.rendered_text` (`src/vn_legal_rag/context/models.py`) **KHÔNG hề in `chunk_id` và `document_id` ra context**!<br>- Thiếu **Exemplars (Few-shot)** cho các ca khó (nhiều văn bản, ngoại lệ, thiếu căn cứ).<br>- Tắt thinking (`/no_think`) + `temperature=0.0` + JSON schema trực tiếp không có trường `reasoning` trước `answer` (hoặc **ThoT - Thread-of-Thought**), dễ làm Qwen3-4B suy luận vội ở câu hỏi nhiều điều kiện.<br>- Chưa tách System Prompt chuẩn của `QueryNormalizer` sang tham số `system_prompt` của `LocalLLM.generate()` (hiện nhồi chung vào user prompt). |
| **Buổi 5** | Agentic AI (Tools, ReAct, Query Decomposition, Reflection, Agentic RAG, MCP) | **Chưa đạt (Mới ở mức Linear Workflow)** | - Kiến trúc hiện tại là một **Workflow tuyến tính cố định** (Normalizer → Retriever → Reranker → Builder → Selector → Generator), phù hợp cho bước baseline theo nguyên tắc "dùng mức ít động nhất đủ giải quyết bài toán" (Slide 11). | - **Chưa phải Agentic RAG**: chưa có vòng lặp *Grade relevance → Rewrite / Re-retrieve / Expand context* khi điểm rerank thấp hoặc thiếu khoản liền kề trong cùng một Điều.<br>- **Chưa có Query Decomposition (Self-Ask)**: câu hỏi pháp lý phức tạp gồm nhiều ý (vd vừa hỏi điều kiện nghỉ việc, vừa hỏi trợ cấp thôi việc) chỉ search một lượt.<br>- **Chưa có Reflection / Self-check**: chưa có bước tự kiểm tra câu trả lời + citation có thực sự bám `selected_context` trước khi trả về user.<br>- Chưa có Tools / MCP (vd tool tra cứu chi tiết toàn bộ Điều luật, kiểm tra văn bản sửa đổi/thay thế). |
| **Buổi 6** | Context Engineering (Sessions, History Compaction, Prefix Stability, Long-term Memory, Async) | **Thiếu toàn bộ phần State/Session** | - Có **Context Pruning** (`ContextSelector`) và tổ chức cấu trúc ngữ cảnh phân tầng (`ContextBuilder`) giúp giảm nhiễu cho LLM 4B. | - **Hoàn toàn stateless (Single-turn)**: `ChatRequest` chỉ nhận `{ "query": str }`; lịch sử chat ở `Chat.tsx` chỉ nằm trong React state, không gửi về backend và mất khi F5.<br>- Chưa có **Session Store** (SQLite/Redis) lưu `events` + `state`, chưa có History Compaction (sliding window / summary).<br>- Chưa tối ưu **KV-cache Prefix Stability** (system prompt trong `LocalLLM` khác nhau giữa Normalizer và Generator, chưa tận dụng prefix caching của `llama.cpp`).<br>- Chưa có **Streaming/SSE** và **Logging/Cost-Latency Tracking**. |
| **Buổi 7** | Agent Memory Architectures (CoALA, Knowledge Graph, Memory Maintenance, Benchmarks) | **Chưa có** | - Phần *Semantic Memory của tri thức luật* được giải quyết bằng Qdrant + SQLite ChunkStore. | - **Chưa mô hình hóa hiệu lực văn bản (Temporal Knowledge Graph / Metadata)**: mới có `issuance_date`, chưa có `effective_date`, `expiry_date`, quan hệ sửa đổi/bổ sung/thay thế/bãi bỏ (như bài toán temporal edge của Zep trong Slide 24).<br>- Chưa có **Episodic / User Session Memory** cho việc hỏi nối tiếp (follow-up questions về cùng tình huống pháp lý của người dùng). |

---

## Phần 2: Các Lỗi & Điểm Yếu Cần Sửa Ngay Phát Hiện Từ Mã Nguồn

1. **Gọi `QueryNormalizer` 2 lần cho mỗi request**:
   - `src/vn_legal_rag/pipeline.py` (dòng 98–105) gọi `self.query_normalizer.normalize(query)` để lấy `normalized_query_text`, sau đó gọi `self.retriever.retrieve(query=query)` và bên trong `src/vn_legal_rag/retrieval/retriever.py` (dòng 146–150) lại gọi `self.query_normalizer.normalize(query)` lần nữa! Làm tốn gấp đôi thời gian suy luận của Qwen3-4B.
2. **LLM không thể trích dẫn đúng `chunk_id` và `document_id`**:
   - `src/vn_legal_rag/generation/prompt.py` yêu cầu LLM trích xuất nguyên văn `chunk_id` và `document_id` từ `CONTEXT`.
   - Nhưng `DocumentContext.rendered_text` và `ArticleContext.rendered_text` trong `src/vn_legal_rag/context/models.py` không hiển thị `document_id` hay `chunk_id`! Kết quả là LLM phải đoán hoặc trả `null`, và `AnswerGenerator` cũng không có bước hậu kiểm (Citation Verifier).
3. **Truy vấn gốc (chưa chuẩn hóa) được đưa vào `Reranker` và `ContextSelector`**:
   - `pipeline.py` (dòng 143, 161) truyền `query` gốc (có thể chứa từ ngữ đời thường như `"sổ đỏ"`, `"nghỉ việc"`) cho `Reranker` và `ContextSelector` (tính lexical overlap!) thay vì kết hợp với `normalized_query_text`.
4. **Reranker mất ngữ cảnh tiêu đề & điều/khoản**:
   - `src/vn_legal_rag/retrieval/reranker.py` (dòng 116–122) chấm điểm `[query, chunk.text]`, không có `title`, `article`, `clause`, `point` — rất bất lợi cho các chunk ngắn kiểu Điểm `a)`, `b)` hoặc Khoản `1.`, `2.`.
5. **Rủi ro lỗi SQLite đa luồng trong FastAPI**:
   - `src/vn_legal_rag/retrieval/chunk_store.py` mở một kết nối `sqlite3.connect(...)` mặc định (`check_same_thread=True`), trong khi `src/api/dependencies.py` cache singleton qua `@lru_cache(maxsize=1)` và endpoint `chat` trong `src/api/main.py` là hàm sync chạy trên threadpool của FastAPI.
6. **Cấu hình phân tán & chưa đồng bộ**:
   - `QdrantStore` (`src/vn_legal_rag/retrieval/qdrant_store.py`) hardcode `host="localhost", port=6333`, còn tham số `database_path=QDRANT_PATH` bị bỏ không dùng.
   - `src/api/dependencies.py` hardcode `max_tokens=768`, `SelectorConfig(max_documents=3, max_chunks=6, max_chunks_per_document=4)`, khác với `scripts/run_rag.py` (`LLM_MAX_TOKENS=512`).
7. **Thư mục `src/vn_legal_rag/evaluation/` đang trống & UI còn placeholder**:
   - `src/vn_legal_rag/evaluation/` chưa có code đánh giá; `data/evaluation/retrieval_eval.jsonl` mới có 7 dòng.
   - `frontend/components/Chat.tsx` (dòng 28) vẫn còn chuỗi placeholder `"Goi y gi gio :(("` ở `EXAMPLE_QUESTIONS`.

---

## Phần 3: To-Do List Cải Tiến Project (Ưu Tiên Theo Mức Độ Tác Động)

### P0 — Sửa Lỗi Nghiêm Trọng & Độ Tin Cậy Cốt Lõi (Làm Ngay)

- [x] **P0.1 — Khử gọi trùng `QueryNormalizer` trong Pipeline & Retriever**
  - *File*: `src/vn_legal_rag/pipeline.py`, `src/vn_legal_rag/retrieval/retriever.py`
  - *Việc cần làm*: Cho phép `Retriever.retrieve()` nhận trực tiếp `normalized_query: NormalizedQuery | None = None` (hoặc `LegalRAGPipeline.run()` gọi normalizer một lần duy nhất rồi truyền object `NormalizedQuery` xuống `Retriever`).
  - *Kết quả mong đợi*: Giảm ~1 lượt gọi Qwen3-4B mỗi truy vấn (~30–50% độ trễ khâu đầu).

- [x] **P0.2 — Đưa `document_id` và `chunk_id` vào Context Render + Thêm Citation Verifier**
  - *File*: `src/vn_legal_rag/context/models.py`, `src/vn_legal_rag/generation/generator.py`, `src/vn_legal_rag/generation/prompt.py`
  - *Việc cần làm*:
    1. Render `Mã văn bản (document_id): ...` ở đầu `[VĂN BẢN]` và `[chunk_id: ...]` gắn cạnh mỗi đoạn chunk trong `ArticleContext.rendered_text`.
    2. Bổ sung bước **Citation Verification** sau `LegalAnswer.model_validate()`: kiểm tra mọi `citation.chunk_id` có tồn tại trong `selected_context`, tự động điền/chuẩn hóa lại `document_id`, `title`, `article`, `clause`, `point`, `issuance_date` từ `ContextChunk` gốc, loại bỏ hoặc gắn cờ citation bịa.
  - *Liên kết Slide*: Buổi 1 (Giảm ảo giác / Self-check), Buổi 3 (Chunk Attribution & Grounding).

- [x] **P0.3 — Đưa thông tin phân cấp pháp lý vào Reranker & Dùng `normalized_query` cho Reranker/Selector**
  - *File*: `src/vn_legal_rag/retrieval/reranker.py`, `src/vn_legal_rag/pipeline.py`, `src/vn_legal_rag/context/selector.py`
  - *Việc cần làm*:
    1. Tạo chuỗi có ngữ cảnh nhẹ cho Reranker (`title + article + clause + point + text`, có giới hạn độ dài để vừa `RERANKER_MAX_LENGTH=2304`).
    2. Truyền `normalized_query_text` (hoặc kết hợp cả original + normalized) vào `Reranker.rerank()` và `ContextSelector.select()` để `lexical_score` không trượt khi user dùng ngôn ngữ đời thường.

- [x] **P0.4 — Đảm bảo Thread-Safety cho SQLite `ChunkStore` & Đồng bộ `config.py`**
  - *File*: `src/vn_legal_rag/retrieval/chunk_store.py`, `src/vn_legal_rag/config.py`, `src/vn_legal_rag/retrieval/qdrant_store.py`, `src/api/dependencies.py`, `scripts/run_rag.py`
  - *Việc cần làm*:
    1. Hỗ trợ `check_same_thread=False` + `threading.Lock` (hoặc `threading.local()` connection) cho các thao tác đọc trong `ChunkStore`.
    2. Đưa `QDRANT_HOST`, `QDRANT_PORT`, `RETRIEVAL_TOP_K`, `RERANK_TOP_K`, `ANSWER_MAX_TOKENS`, `SELECTOR_*` vào `config.py` (hỗ trợ đọc biến môi trường qua `python-dotenv`).

- [x] **P0.5 — Dọn placeholder Frontend & Bổ sung Endpoint xem nội dung gốc (`Source Viewer`)**
  - *File*: `frontend/components/Chat.tsx`, `frontend/components/CitationCard.tsx`, `frontend/lib/api.ts`, `src/api/main.py`
  - *Việc cần làm*:
    1. Thay `EXAMPLE_QUESTIONS` trong `Chat.tsx` bằng các câu hỏi pháp luật thực tế (Lao động, Đất đai, Hôn nhân, Giao thông...).
    2. Thêm `GET /api/chunks/{chunk_id}` trên FastAPI (tra từ `ChunkStore`) và nút "Xem nội dung điều luật gốc" ngay trên `CitationCard.tsx`.

---

### P1 — Nâng Cấp RAG 2.0 & Prompt Engineering (Theo Buổi 3 & Buổi 4)

- [x] **P1.1 — Triển khai Hybrid Search (Dense + BM25/Sparse) với RRF**
  - *File*: `src/vn_legal_rag/retrieval/` (module mới `bm25_store.py` hoặc Qdrant Sparse Vector), `retriever.py`, `scripts/build_index.py`
  - *Việc cần làm*: Kết hợp tìm kiếm ngữ nghĩa E5 hiện tại với tìm kiếm từ khóa BM25 (hoặc Qdrant sparse/full-text index trên `text + title + article`) rồi hợp nhất bằng **Reciprocal Rank Fusion (RRF)** thay vì chỉ `max(score)` giữa 3 biến thể vector query. Đặc biệt hữu ích cho số hiệu văn bản (`145/2020/NĐ-CP`), tên Điều (`Điều 36`), mức phạt cụ thể.
  - *Liên kết Slide*: Buổi 1 (Slide 27), Buổi 3 (Slide 25, 34, 36).

- [x] **P1.2 — Context Expansion (Mở rộng các Khoản/Điểm liền kề trong cùng Điều)**
  - *File*: `src/vn_legal_rag/retrieval/chunk_store.py`, `src/vn_legal_rag/context/builder.py` (hoặc module `context/expander.py`)
  - *Việc cần làm*: Truy vấn các chunk liền kề (`chunk_index - 1`, `chunk_index + 1` hoặc cùng `document_id + article_no`) từ SQLite `ChunkStore` cho các chunk top đầu để không bỏ sót điều kiện ngoại lệ/khoản tham chiếu. (Có trong Roadmap `README.md`).

- [x] **P1.3 — Chuẩn hóa Chunking theo Token thay vì chỉ Ký tự**
  - *File*: `src/vn_legal_rag/chunking/length_splitter.py`
  - *Việc cần làm*: Đếm độ dài theo tokenizer của `intfloat/multilingual-e5-base` (tối đa ~400–450 tokens nội dung để chừa chỗ cho `article + clause + point` nằm gọn trong ngưỡng 512 tokens).
  - *Liên kết Slide*: Buổi 3 (Slide 18).

- [x] **P1.4 — Nâng cấp Prompting: Thread-of-Thought (ThoT) / Reasoning Field & Few-shot Exemplars**
  - *File*: `src/vn_legal_rag/generation/models.py`, `src/vn_legal_rag/generation/prompt.py`, `src/vn_legal_rag/llm/llama_cpp.py`, `src/vn_legal_rag/query/normalizer.py`
  - *Việc cần làm*:
    1. Thử nghiệm thêm trường `reasoning: str | None` (đặt **trước** `answer` trong schema `LegalAnswer`, theo kỹ thuật ThoT/CoT cho ngữ cảnh nhiều điều khoản) để đánh giá mức cải thiện trên câu hỏi nhiều điều kiện/ngoại lệ.
    2. Thêm 1–2 few-shot exemplars chuẩn (case đủ căn cứ + case `insufficient_evidence=true` + case phân biệt ngoại lệ).
    3. Truyền `SYSTEM_PROMPT` đúng qua tham số `system_prompt` của `LocalLLM.generate()` trong `QueryNormalizer` và tận dụng **Prefix Stability** cho KV-cache.
    4. Thêm cơ chế retry/repair JSON khi `LocalLLM` sinh JSON bị cắt hoặc sai schema.
  - *Liên kết Slide*: Buổi 4 (Slide 16–20, 26), Buổi 6 (Slide 21).

- [x] **P1.5 — Bổ sung Metadata Hiệu Lực Pháp Lý & Bộ Lọc Metadata trước Retrieval**
  - *File*: `src/vn_legal_rag/models/`, `src/vn_legal_rag/retrieval/qdrant_store.py`, `src/vn_legal_rag/context/selector.py`
  - *Việc cần làm*: Bổ sung/trích xuất `effective_date`, `expiry_date`, `legal_status` (còn hiệu lực / hết hiệu lực / được hợp nhất) nếu có trong dataset hoặc parser; hỗ trợ **Metadata Pre-filtering** trên Qdrant theo `legal_type` / `legal_sectors` / trạng thái hiệu lực.
  - *Liên kết Slide*: Buổi 1 (Slide 27), Buổi 3 (Slide 34), Buổi 7 (Slide 24).

---

### P2 — Evaluation Pipeline, Guardrails & Production Readiness (Theo Buổi 1, 2, 3, 6)

- [ ] **P2.1 — Xây dựng Module Đánh Giá Tự Động trong `src/vn_legal_rag/evaluation/`** (phần code hoàn tất; còn gán nhãn gold cho 44 truy vấn)
  - *File*: `src/vn_legal_rag/evaluation/` (đang trống), mở rộng `data/evaluation/retrieval_eval.jsonl`
  - *Việc cần làm*:
    1. Mở rộng tập `retrieval_eval.jsonl` lên tối thiểu 50–100 câu hỏi đa dạng (đã có 50; cần bổ sung nhãn gold cho 44 câu truy vấn chưa gán nhãn).
    2. Cài đặt metric **Retrieval**: `Recall@K`, `Precision@K`, `MRR`, `NDCG@K`.
    3. Cài đặt metric **Generation (RAGAS / LLM-as-a-judge)**: `Context Adherence` (Faithfulness), `Chunk Attribution`, `Completeness`, `Citation Validity` (tỷ lệ citation tồn tại thật trong context), `Negative Rejection Accuracy`.
    4. Đo và log **Latency breakdown** (normalize, embed, search, rerank, select, generate) & token usage.
  - *Liên kết Slide*: Buổi 1 (Slide 31), Buổi 3 (Slide 27, 45–47).

- [x] **P2.2 — Triển khai Guardrails & Safety Testing (7 Nhóm Kịch Bản Buổi 3)**
  - *File*: `src/vn_legal_rag/guardrails/` (mới), `src/api/main.py`, `tests/test_safety.py`
  - *Việc cần làm*:
    1. **Input Guardrails**: Chặn prompt injection / prefix injection / jailbreak cơ bản, phát hiện và che/cảnh báo **PII** (CCCD, SĐT, số tài khoản) trước khi ghi log hoặc lưu session; kiểm soát câu hỏi **Out-of-Domain** (ngoài pháp luật Việt Nam).
    2. **Output Guardrails**: Xác thực schema + citation grounding + kiểm tra không bịa đặt tên bot/tư vấn hành vi trái pháp luật (Non-Compliance).
    3. **API Operational Safety**: Rate limiting cho `/api/chat` (quan trọng khi public qua Cloudflare Tunnel), optional API key / shared secret header, siết CORS `allow_methods=["GET", "POST"]`, thêm structured logging (`loguru`) để observability.
  - *Liên kết Slide*: Buổi 1 (Slide 33), Buổi 3 (Slide 28, 45–52), Buổi 6 (Slide 11, 45).

- [x] **P2.3 — Streaming / SSE cho Trải Nghiệm Thời Gian Thực**
  - *File*: `src/api/main.py`, `src/vn_legal_rag/pipeline.py`, `frontend/lib/api.ts`, `frontend/components/Chat.tsx`
  - *Việc cần làm*: Thêm endpoint `POST /api/chat/stream` (SSE) phát tiến trình từng giai đoạn (`normalizing` → `retrieving` → `reranking` → `building_context` → `generating` → `done`) để giảm cảm giác chờ đợi khi chạy Qwen3-4B local.

---

### P3 — Context Engineering, Sessions/Memory & Agentic RAG (Theo Buổi 5, 6, 7)

- [ ] **P3.1 — Hỗ trợ Multi-Turn Conversation với Session Store Bền Vững**
  - *File*: `src/vn_legal_rag/memory/session_store.py` (mới), `src/api/schemas.py`, `src/api/main.py`, `frontend/components/Chat.tsx`
  - *Việc cần làm*:
    1. Thêm `session_id` trong `ChatRequest` / `ChatResponse`.
    2. Lưu `events` (lịch sử hỏi–đáp, append-only) + `state` (ngữ cảnh vụ việc đang trao đổi) vào SQLite/Redis với PII redaction trước khi lưu.
    3. Áp dụng **History Compaction** (Sliding window N lượt gần nhất + tóm tắt khi dài) chỉ trên **payload gửi cho LLM**, giữ nguyên bản đầy đủ trong store; truyền lịch sử vào `QueryNormalizer` để xử lý câu hỏi nối tiếp (vd: *"Thế còn trường hợp thử việc thì sao?"*).
  - *Liên kết Slide*: Buổi 6 (Slide 7–11, 16–19).

- [ ] **P3.2 — Nâng cấp từ Linear Workflow lên Agentic / Adaptive RAG**
  - *File*: `src/vn_legal_rag/agent/` (mới) hoặc mở rộng `pipeline.py`
  - *Việc cần làm*:
    1. **Adaptive Routing**: Phân loại độ phức tạp câu hỏi (chào hỏi/OOD → không cần RAG; câu hỏi đơn → Simple RAG; câu hỏi nhiều ý/phức tạp → Agentic RAG).
    2. **Query Decomposition**: Tự động tách câu hỏi đa ý thành các truy vấn con, truy hồi song song rồi tổng hợp.
    3. **Corrective / Self-RAG Loop**: Chấm điểm mức đủ bằng chứng sau Rerank/Select (`Grade relevance`); nếu bằng chứng yếu/thiếu, tự động viết lại truy vấn hoặc mở rộng chunk liền kề (tối đa 1–2 vòng lặp) trước khi kết luận `insufficient_evidence=true`.
  - *Liên kết Slide*: Buổi 5 (Slide 23, 26, 27, 32–34).

- [ ] **P3.3 — Bộ nhớ dài hạn (User Memory) & Đồ thị văn bản luật (Temporal Knowledge Graph)**
  - *File*: Nghiên cứu mở rộng kiến trúc tương lai
  - *Việc cần làm*:
    1. Nếu mở rộng thành trợ lý cá nhân hóa: thiết kế pipeline **Extract → Consolidate (`CREATE/UPDATE/DELETE`) → Retrieve (`Relevance + Recency + Importance`)** chạy async sau khi trả lời (không chặn user).
    2. Xây dựng đồ thị liên kết văn bản luật (Luật → Nghị định hướng dẫn → Văn bản hợp nhất → Sửa đổi/Thay thế theo thời gian) để giải quyết triệt để bài toán xung đột hiệu lực.
  - *Liên kết Slide*: Buổi 6 (Slide 31–37, 44), Buổi 7 (Slide 24, 44).

---

## Phần 4: Đề Xuất Lộ Trình Thực Hiện Theo Sprint (Agile)

- **Sprint 1 (Fix Core & Grounding)**: P0.1, P0.2, P0.3, P0.4, P0.5.
- **Sprint 2 (RAG 2.0 & Prompting)**: P1.1 (Hybrid Search), P1.2 (Context Expansion), P1.3 (Token-aware Chunking), P1.4 (Prompt/ThoT/Retry).
- **Sprint 3 (Evaluation & Guardrails)**: P2.1 (Eval suite + 50–100 câu), P2.2 (Guardrails + Safety test + Rate limit), P2.3 (SSE Streaming).
- **Sprint 4 (Stateful & Agentic)**: P3.1 (Session & Multi-turn), P3.2 (Adaptive/Corrective RAG & Query Decomposition), P1.5 / P3.3 (Effective-date & Legal Graph).
