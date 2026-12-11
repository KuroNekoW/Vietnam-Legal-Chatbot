# Trạng Thái Hiện Tại Của Project (Vietnam Legal Chatbot)

> **Cập nhật lần cuối:** 2026-12-11
> **Quy tắc vận hành:** Xem `docs/AGENT_RULES.md`. Danh sách cải tiến chi tiết theo giáo trình: `docs/IMPROVEMENT_TODO.md`.

---

## 1. Tổng Quan Kiến Trúc & Stack Hiện Tại

- **Embedding:** `intfloat/multilingual-e5-base` (768 chiều) — `src/vn_legal_rag/embedding/model.py`
- **Vector Store:** Qdrant (Docker `localhost:6333`, collection `legal_documents`) — `src/vn_legal_rag/retrieval/qdrant_store.py`
- **Text & Metadata Store:** SQLite `ChunkStore` (`data/retrieval/chunk_store.db`) — `src/vn_legal_rag/retrieval/chunk_store.py`
- **Reranker:** `AITeamVN/Vietnamese_Reranker` — `src/vn_legal_rag/retrieval/reranker.py`
- **Local LLM:** `models/Qwen3-4B-Q4_K_M.gguf` qua `llama-cpp-python` (`LocalLLM`) — `src/vn_legal_rag/llm/llama_cpp.py`
- **Backend API:** FastAPI (`GET /api/health`, `POST /api/chat`) — `src/api/main.py`
- **Frontend UI:** Next.js / React (`frontend/app/`, `frontend/components/`)

---

## 2. Những Việc Đã Hoàn Thành

### Giai đoạn 1 — Thu thập & Tiền xử lý dữ liệu
- [x] Ingestion & làm sạch văn bản luật (`src/vn_legal_rag/ingestion/`, `src/vn_legal_rag/preprocessing/`)
- [x] Lọc loại văn bản cho phép (`DocumentFilter`: Hiến pháp, Luật, Văn bản hợp nhất, Pháp lệnh, Nghị định)
- [x] Chunking phân cấp theo cấu trúc luật (`LegalSplitter` → `ClauseSplitter` → `PointSplitter` → `LengthSplitter` với `chunk_size=1000`, `overlap=200`) và sinh `chunk_id` deterministic
- [x] Xuất dữ liệu và xây dựng SQLite `ChunkStore` (`scripts/export_chunks.py`, `scripts/build_chunk_store.py`)
- [x] Contextual embedding & lập chỉ mục lên Qdrant (`IndexBuilder.build_embedding_text`, `scripts/build_index.py`)

### Giai đoạn 2 — Retrieval & Reranking
- [x] Chuẩn hóa truy vấn bằng local Qwen3-4B (`QueryNormalizer` → `NormalizedQuery` với `normalized_query`, `question_intent`, `keywords`, `constraints`, `temporal_constraints`)
- [x] Multi-query semantic retrieval (`original`, `normalized`, `normalized_enriched`) qua Qdrant + SQLite lookup (`Retriever`)
- [x] Cross-encoder reranking tiếng Việt và loại trùng lặp tương đương (`Reranker`)

### Giai đoạn 3 — Context Construction & Selection
- [x] Tái cấu trúc ngữ cảnh phân tầng Văn bản → Điều → Khoản → Điểm (`ContextBuilder`)
- [x] Lọc nhiễu ngữ cảnh theo trọng số: reranker (70%), lexical (15%), recency (5%), special-case awareness (10%) (`ContextSelector`, `SelectorConfig`)

### Giai đoạn 4 — Answer Generation
- [x] Prompt hệ thống & prompt người dùng tiếng Việt bám ngữ cảnh (`src/vn_legal_rag/generation/prompt.py`)
- [x] Sinh câu trả lời JSON có cấu trúc và validate bằng Pydantic (`AnswerGenerator`, `LegalAnswer`, `AnswerCitation`)
- [x] Hỗ trợ trạng thái `insufficient_evidence` khi không đủ căn cứ

### Giai đoạn 5 — Ứng dụng (API, CLI & UI)
- [x] Runner CLI end-to-end (`scripts/run_rag.py`)
- [x] FastAPI backend với `/api/health`, `/api/chat`, `GET /api/chunks/{chunk_id}` (`Source Viewer`) và cấu hình CORS cho localhost + Vercel
- [x] Giao diện Next.js (`Chat.tsx`, `ChatMessage.tsx`, `CitationCard.tsx` hỗ trợ xem văn bản gốc, `DebugPanel.tsx`, `ThemeToggle.tsx`, `SealMark.tsx`)
- [x] Bộ unit tests (`tests/test_answer_generator.py`, `tests/test_answer_schema.py`, `tests/test_p0_fixes.py`) và 7 mẫu gán nhãn mở đầu trong `data/evaluation/retrieval_eval.jsonl`
- [x] Bộ tài liệu quy chuẩn làm việc & kế hoạch cải tiến (`AGENTS.md`, `docs/AGENT_RULES.md`, `docs/PROJECT_STATUS.md`, `docs/IMPROVEMENT_TODO.md`)
- [x] Hoàn thiện toàn bộ sửa lỗi ưu tiên **P0 (P0.1 – P0.5)**: khử gọi trùng `QueryNormalizer`, render `document_id`/`chunk_id` + hậu kiểm `Citation Verifier`, đưa phân cấp pháp lý vào `Reranker` + dùng `normalized_query` cho `Reranker`/`ContextSelector`, đảm bảo thread-safety SQLite `ChunkStore` + đồng bộ `config.py`, dọn placeholder UI + bổ sung `Source Viewer`

---

## 3. Những Việc Chưa Hoàn Thành & Lỗi Tồn Đọng Đã Biết

> Chi tiết kế hoạch xử lý xem tại `docs/IMPROVEMENT_TODO.md`.

### Lỗi kỹ thuật cần ưu tiên (P0) — Đã hoàn thành
- [x] **P0.1:** Khử việc gọi `QueryNormalizer.normalize()` 2 lần cho mỗi request (trong `LegalRAGPipeline.run()` và `Retriever.retrieve()`).
- [x] **P0.2:** Đưa `document_id` và `chunk_id` vào chuỗi render context (`src/vn_legal_rag/context/models.py`) để LLM trích dẫn được thật, kèm bước hậu kiểm Citation Verifier.
- [x] **P0.3:** Đưa thông tin phân cấp (`title`, `article`, `clause`, `point`) vào input của `Reranker` và truyền `normalized_query_text` cho `Reranker`/`ContextSelector`.
- [x] **P0.4:** Fix thread-safety cho SQLite `ChunkStore` (`check_same_thread=False` + `threading.RLock`) và gom các hằng số còn phân tán về `config.py`.
- [x] **P0.5:** Xóa placeholder `"Goi y gi gio :(("` ở `frontend/components/Chat.tsx` và bổ sung API (`GET /api/chunks/{chunk_id}`) + UI xem văn bản gốc trên `CitationCard.tsx`.

### Tính năng chưa hoàn thiện / Mở rộng (P1 – P3)
- [ ] **P1 — RAG 2.0 & Prompting:** Hybrid Search (Dense + BM25 + RRF), Context Expansion các khoản liền kề trong cùng Điều, chunking theo token (<= 512 tokens), cải tiến prompt (ThoT/reasoning, few-shot, KV-cache prefix stability, JSON retry), metadata hiệu lực văn bản (`effective_date`, `legal_status`).
- [ ] **P2 — Evaluation & Guardrails:** Viết code đánh giá trong `src/vn_legal_rag/evaluation/` (đang trống), mở rộng `retrieval_eval.jsonl` lên 50–100 câu, bổ sung Guardrails (PII, prompt injection, out-of-domain, rate limiting) và SSE streaming.
- [ ] **P3 — Stateful & Agentic RAG:** Session Store đa lượt + History Compaction, Adaptive/Corrective RAG + Query Decomposition, Long-term User Memory / Temporal Legal Knowledge Graph.

---

## 4. Lịch Sử Chỉnh Sửa (Changelog)

### [2026-12-11 23:00] — Hoàn thiện, rà soát và kiểm thử toàn bộ hạng mục P0 (P0.1 – P0.5)
- **Yêu cầu / Mục tiêu:** Thực hiện và kiểm chứng toàn bộ backlog ưu tiên `P0` (`P0.1`–`P0.5`) trong `docs/IMPROVEMENT_TODO.md`.
- **Đã thực hiện:**
  - **P0.1:** Rà soát và hoàn thiện cơ chế truyền `normalized_query` từ `LegalRAGPipeline.run()` sang `Retriever.retrieve()` để chỉ gọi `QueryNormalizer.normalize()` 1 lần/request; dùng `effective_query` cho `Reranker` và `query + effective_query` cho `ContextSelector`.
  - **P0.2:** Render `Mã văn bản (document_id)` và `[chunk_id: ...]` trong `src/vn_legal_rag/context/models.py`; chuẩn hóa `_verify_citations` và `_match_chunk_by_metadata` trong `src/vn_legal_rag/generation/generator.py` (ghi đè metadata `article`/`clause`/`point`/`issuance_date` từ `ContextChunk` gốc thay vì giữ metadata suy đoán của LLM, bổ sung lọc theo `point` khi match metadata, loại bỏ citation bịa và ghi cảnh báo vào `note`).
  - **P0.3:** Bổ sung `Reranker.build_rerank_text()` ghép `Văn bản: <title>`, `article`, `clause`, `point` trước `text` khi chấm điểm cross-encoder.
  - **P0.4:** Cấu hình `check_same_thread=False` + `threading.RLock` trong `ChunkStore`; tập trung `QDRANT_HOST`, `QDRANT_PORT`, `QDRANT_COLLECTION`, `RETRIEVAL_TOP_K`, `RERANK_TOP_K`, `SELECTOR_*`, `ANSWER_MAX_TOKENS` vào `src/vn_legal_rag/config.py` và dùng thống nhất ở `src/api/dependencies.py`, `src/api/main.py`, `src/vn_legal_rag/retrieval/qdrant_store.py`, `scripts/run_rag.py`.
  - **P0.5:** Thay `EXAMPLE_QUESTIONS` trong `frontend/components/Chat.tsx` bằng 4 câu hỏi pháp luật thực tế; bổ sung `GET /api/chunks/{chunk_id}` (`ChunkDetailResponse`, fallback an toàn khi `text` là `None`) trên FastAPI và tính năng "Xem nội dung gốc" trong `frontend/components/CitationCard.tsx` + `frontend/lib/api.ts` + `frontend/app/globals.css`.
  - Tạo mới bộ unit test `tests/test_p0_fixes.py` (10 test cases) bao phủ toàn bộ `P0.1`–`P0.5` và cập nhật trạng thái hoàn thành trong `docs/IMPROVEMENT_TODO.md`.
- **Files bị ảnh hưởng:**
  - `src/vn_legal_rag/config.py`, `src/vn_legal_rag/pipeline.py`, `src/vn_legal_rag/retrieval/retriever.py`, `src/vn_legal_rag/retrieval/reranker.py`, `src/vn_legal_rag/retrieval/chunk_store.py`, `src/vn_legal_rag/retrieval/qdrant_store.py`, `src/vn_legal_rag/context/models.py`, `src/vn_legal_rag/generation/generator.py` (chỉnh sửa)
  - `src/api/dependencies.py`, `src/api/main.py`, `src/api/schemas.py`, `scripts/run_rag.py` (chỉnh sửa)
  - `frontend/components/Chat.tsx`, `frontend/components/CitationCard.tsx`, `frontend/lib/api.ts`, `frontend/app/globals.css` (chỉnh sửa)
  - `tests/test_p0_fixes.py` (tạo mới)
  - `docs/IMPROVEMENT_TODO.md`, `docs/PROJECT_STATUS.md` (chỉnh sửa)
- **Kiểm thử / Xác minh:**
  - `pytest tests/test_p0_fixes.py tests/test_answer_generator.py tests/test_answer_schema.py -v`: **18 passed in 11.14s** (dùng fake/mock cho LLM, Embedding, Qdrant và SQLite tạm).
  - `npx tsc --noEmit` và `npx eslint components/Chat.tsx components/CitationCard.tsx lib/api.ts` trong `frontend/`: pass (exit code 0). Lưu ý: `npm run lint` toàn repo còn 1 lỗi có sẵn ở `frontend/components/ThemeToggle.tsx` (không đụng tới trong P0); `npm run build` thất bại ở bước tải Google Fonts do môi trường sandbox không có mạng; các test integration cần Qdrant/Qwen3-4B thật (`tests/test_retrieval.py`, `tests/test_reranker.py`, `tests/test_context_integration.py`) chưa chạy.
- **Việc còn lại / Ghi chú:** Sẵn sàng chuyển sang các hạng mục **P1** (Hybrid Search, Context Expansion, Token-aware Chunking, Prompt ThoT/Few-shot/Retry).

### [2026-12-11 22:24] — Tạo `AGENTS.md` ở thư mục gốc dẫn tới `docs/AGENT_RULES.md`
- **Yêu cầu / Mục tiêu:** Tạo file `AGENTS.md` ở thư mục gốc của project để tự động hướng dẫn Agent đọc và tuân thủ `docs/AGENT_RULES.md` và `docs/PROJECT_STATUS.md`.
- **Đã thực hiện:**
  - Tạo `AGENTS.md` tại root repository dẫn chiếu tới `docs/AGENT_RULES.md`, `docs/PROJECT_STATUS.md`, và `docs/IMPROVEMENT_TODO.md` kèm tóm tắt vòng lặp bắt buộc Trước / Trong / Sau mỗi yêu cầu.
  - Cập nhật trạng thái và lịch sử chỉnh sửa trong `docs/PROJECT_STATUS.md` theo đúng quy tắc tại `docs/AGENT_RULES.md`.
- **Files bị ảnh hưởng:**
  - `AGENTS.md` (tạo mới)
  - `docs/PROJECT_STATUS.md` (chỉnh sửa)
- **Kiểm thử / Xác minh:** Chỉ bổ sung file tài liệu hướng dẫn, không sửa mã nguồn thực thi.
- **Việc còn lại / Ghi chú:** Sẵn sàng thực hiện các hạng mục `P0` trong `docs/IMPROVEMENT_TODO.md`.

### [2026-12-11 22:17] — Thiết lập quy tắc Agent & tài liệu theo dõi trạng thái dự án
- **Yêu cầu / Mục tiêu:** Tạo file quy tắc cho Agent tại `docs/` yêu cầu đối chiếu quy tắc, đọc trạng thái project trước khi làm, và cập nhật trạng thái + lịch sử chỉnh sửa sau khi hoàn thành.
- **Đã thực hiện:**
  - Tạo file quy tắc hoạt động cho Agent quy định quy trình Trước / Trong / Sau khi thực hiện yêu cầu và mẫu ghi changelog.
  - Tạo file trạng thái dự án khởi tạo từ hiện trạng thực tế của `README.md`, `src/`, `scripts/`, `frontend/`, `data/` và `docs/IMPROVEMENT_TODO.md`.
- **Files bị ảnh hưởng:**
  - `docs/AGENT_RULES.md` (tạo mới)
  - `docs/PROJECT_STATUS.md` (tạo mới)
- **Kiểm thử / Xác minh:** Kiểm tra đối chiếu trực tiếp cấu trúc file và symbol trong mã nguồn; chưa sửa code chạy nên chưa cần chạy test suite.
- **Việc còn lại / Ghi chú:** Bắt đầu xử lý các task ưu tiên `P0` trong `docs/IMPROVEMENT_TODO.md` khi có yêu cầu tiếp theo.

### [2026-12-11 22:10] — Đối chiếu Slide môn học (Buổi 1–7) và lập To-Do List cải tiến
- **Yêu cầu / Mục tiêu:** Đọc toàn bộ slide trong `docs/slide/` và đối chiếu với `README.md` + mã nguồn project để đánh giá mức độ đáp ứng và lập danh sách việc cần sửa/cải tiến.
- **Đã thực hiện:**
  - Đọc và phân tích 7 bộ slide (`Buoi_1_AI_Engineering_2026.md` → `Buoi_7_Agent_Memory_Architectures.md`).
  - Rà soát code backend, pipeline, retrieval, context, generation, evaluation và frontend để phát hiện các bug thực tế và khoảng trống kiến trúc.
  - Lập bảng đối chiếu và to-do list phân tầng `P0`–`P3` kèm lộ trình Sprint.
- **Files bị ảnh hưởng:**
  - `docs/IMPROVEMENT_TODO.md` (tạo mới)
- **Kiểm thử / Xác minh:** Chỉ đọc và phân tích tĩnh, không chỉnh sửa mã nguồn.
- **Việc còn lại / Ghi chú:** Chuyển sang triển khai các hạng mục `P0` theo ưu tiên.
