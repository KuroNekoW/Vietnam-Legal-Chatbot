# Quy Tắc Làm Việc Của AI Agent (Vietnam Legal Chatbot)

File này định nghĩa quy trình và nguyên tắc bắt buộc cho AI Agent mỗi khi tiếp nhận và thực hiện bất kỳ yêu cầu nào trong workspace `Vietnam-Legal-Chatbot`.

---

## 1. Quy Trình Bắt Buộc Cho Mỗi Yêu Cầu

### Bước 1: Trước khi thực hiện (Đọc & Đối chiếu ngữ cảnh)
1. **Đọc lại file quy tắc này** (`docs/AGENT_RULES.md`) để kiểm tra đầy đủ các bước phải tuân thủ.
2. **Đọc file trạng thái project** (`docs/PROJECT_STATUS.md`) để nắm rõ:
   - Hiện trạng các module và tính năng đang chạy.
   - Những việc đã hoàn thành, đang làm dở, hoặc lỗi đã biết.
   - Các thay đổi gần nhất trong lịch sử chỉnh sửa.
3. **Tham chiếu danh sách cải tiến** (`docs/IMPROVEMENT_TODO.md`) nếu yêu cầu liên quan tới sửa lỗi tồn đọng, nâng cấp RAG, Prompting, Evaluation, Guardrails, Session/Memory hoặc Agentic RAG.
4. Nếu yêu cầu có chạm vào `frontend/`, đọc thêm `frontend/AGENTS.md` trước khi sửa code Next.js.

### Bước 2: Trong khi thực hiện (Nguyên tắc kỹ thuật & Kiến trúc)
1. **Tôn trọng kiến trúc phân tầng của dự án** (theo `README.md`):
   ```text
   Frontend (Next.js)
      ↓ HTTP (FastAPI)
   src/api/
      ↓
   LegalRAGPipeline (src/vn_legal_rag/pipeline.py)
      ↓
   Query / Retrieval / Context / Generation / (Guardrails / Evaluation / Memory)
      ↓
   Models / Storage (Qwen3-4B, E5, Reranker, Qdrant, SQLite ChunkStore)
   ```
   - Không để frontend truy cập trực tiếp Qdrant, SQLite hay model local.
   - Giữ tách bạch trách nhiệm từng module: `Retriever` không render UI, `ContextBuilder` không tự quyết định hiệu lực pháp luật, `AnswerGenerator` không tự thực hiện retrieval.
2. **Tập trung cấu hình tại `src/vn_legal_rag/config.py`**:
   - Không nhân bản đường dẫn model, DB, tên collection hoặc tham số dùng chung ở nhiều file rời rạc.
3. **Chất lượng code & Tính toàn vẹn tài liệu**:
   - Không nhân bản logic; tách helper dùng chung khi cần.
   - Giữ nguyên comment/docstring hiện có nếu không liên quan tới phần thay đổi.
   - Không bịa đặt đường dẫn, tên hàm, hành vi code hoặc kết quả kiểm thử chưa trực tiếp chạy.
4. **Kiểm thử sau khi sửa code**:
   - Chạy các unit test / integration test / lint / build liên quan sau lần chỉnh sửa cuối cùng (ví dụ `pytest tests/...` hoặc `python tests/test_*.py`).
   - Chỉ báo cáo test "đạt" khi đã trực tiếp chạy và quan sát toàn bộ case pass. Nếu chưa chạy được (do thiếu GPU/Docker/Qdrant đang tắt...), phải nêu rõ phạm vi chưa kiểm thử.

### Bước 3: Sau khi thực hiện xong (Cập nhật Trạng thái & Lịch sử — BẮT BUỘC)
Mỗi khi hoàn thành yêu cầu có thay đổi code, cấu hình, dữ liệu hoặc tài liệu dự án, Agent **bắt buộc** phải:

1. **Cập nhật `docs/PROJECT_STATUS.md`**:
   - Cập nhật mục **Đã hoàn thành** / **Chưa hoàn thành & Lỗi tồn đọng** cho khớp với thực tế mới nhất của repo.
   - Nếu công việc xử lý một mục trong `docs/IMPROVEMENT_TODO.md`, đánh dấu `[x]` vào mục tương ứng trong file đó.
   - **Thêm bản ghi mới vào đầu phần `Lịch sử chỉnh sửa (Changelog)`** theo mẫu chuẩn bên dưới.
2. **Không cập nhật changelog nếu yêu cầu chỉ là hỏi–đáp thuần túy** (chỉ đọc code/giải thích, không sửa bất kỳ file nào và không thay đổi trạng thái công việc).

---

## 2. Mẫu Ghi Lịch Sử Chỉnh Sửa Trong `docs/PROJECT_STATUS.md`

Mỗi entry mới thêm vào đầu danh sách lịch sử (mới nhất ở trên cùng) theo định dạng:

```markdown
### [YYYY-MM-DD HH:mm] — <Tiêu đề ngắn gọn của công việc>
- **Yêu cầu / Mục tiêu:** <Tóm tắt yêu cầu của người dùng hoặc task ID từ IMPROVEMENT_TODO.md>
- **Đã thực hiện:**
  - <Mô tả cụ thể thay đổi 1>
  - <Mô tả cụ thể thay đổi 2>
- **Files bị ảnh hưởng:**
  - `<relative/path/to/file1>` (tạo mới / chỉnh sửa / xóa)
  - `<relative/path/to/file2>`
- **Kiểm thử / Xác minh:** <Lệnh đã chạy và kết quả thực tế, hoặc ghi rõ nếu chỉ kiểm tra tĩnh / chưa chạy>
- **Việc còn lại / Ghi chú:** <Các bước tiếp theo nếu còn dang dở, hoặc "Không">
```

---

## 3. Checklist Đối Chiếu Nhanh Trước Khi Kết Thúc Lượt Làm Việc

- [ ] Đã đọc `docs/AGENT_RULES.md` và `docs/PROJECT_STATUS.md` trước khi làm chưa?
- [ ] Code mới có tuân thủ đúng phân tầng và dùng cấu hình từ `src/vn_legal_rag/config.py` chưa?
- [ ] Đã chạy test/kiểm tra sau lần sửa cuối cùng chưa?
- [ ] Đã cập nhật `docs/PROJECT_STATUS.md` (trạng thái + lịch sử chỉnh sửa theo ngày) và `docs/IMPROVEMENT_TODO.md` (nếu có) chưa?
- [ ] Câu trả lời cuối cùng có dẫn link file chính xác và chỉ nêu những kết quả đã trực tiếp kiểm chứng chưa?
