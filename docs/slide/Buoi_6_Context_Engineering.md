# Buổi 6 – Context Engineering

## Slide 1

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO

Context Engineering
Sessions & Memory · Phiên làm việc & Bộ nhớ
Xây dựng agent có trạng thái: ngữ cảnh ngắn hạn và bộ nhớ dài hạn

Sessions

Long Context

Memory

Procedural

TS. Đặng Văn Thìn · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

Production

## Slide 2

NỘI DUNG

Chương trình buổi học
Vòng đời ngữ cảnh của một agent — từ phiên ngắn hạn đến bộ nhớ dài hạn, kèm ví dụ code.
A · Context Engineering

E · Memory Pipeline

Bộ môn chuẩn bị ngữ cảnh cho mỗi lượt

trích xuất → hợp nhất → truy hồi

B · Sessions (ngắn hạn)

F · Procedural Memory

events, state và cách lưu trữ bền vững

agent tự cải thiện qua kinh nghiệm

C · Quản lý ngữ cảnh dài

G · Production & Đánh giá

nén lịch sử, cache, đổi model giữa chừng

async, bảo mật, đo lường hiệu quả

D · Memory (dài hạn)

H · Tổng kết

bộ nhớ xuyên phiên, các loại & phạm vi

các điểm mấu chốt cần nhớ

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

2

## Slide 3

PHẦN A

Context Engineering

Agent có trạng thái bắt đầu từ đây — nghệ thuật chuẩn bị đúng ngữ cảnh cho model ở mỗi lượt.

## Slide 4

CONTEXT ENGINEERING

Từ Prompt Engineering đến Context Engineering
Mỗi lượt, bạn gửi lại TOÀN BỘ danh sách messages cho model. Chính việc "gửi lại" này là ràng buộc mà Context Engineering giải quyết.

Prompt Engineering

Context Engineering

Tạo system prompt tĩnh tối ưu câu chữ, ví dụ, định dạng

Lắp ráp động cả payload quyết định theo từng lượt

Làm một lần dùng lại ở mọi nơi

Chọn lọc lịch sử, bộ nhớ, công cụ, kết quả RAG

Cần thiết nhưng chưa đủ

Mỗi lượt cân nhắc nên đưa gì vào ngữ cảnh

Context Engineering là "mise en place" của agent: chuẩn bị sẵn mọi nguyên liệu trước khi model bắt đầu "nấu".

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

4

## Slide 5

CONTEXT ENGINEERING

Vòng lặp mỗi lượt (The Per-Turn Cycle)
Bốn bước biến một lượt hội thoại thành một lời gọi model có đầy đủ ngữ cảnh.

Fetch

Prepare

Invoke

Upload

Lấy bộ nhớ, RAG, lịch sử

Lắp ráp payload

Gọi LLM + công cụ

Lưu trạng thái mới

blocking

blocking

async

Fetch & Prepare là blocking — lời gọi LLM chưa thể bắt đầu đến khi ngữ cảnh sẵn sàng.
Upload chạy async — đừng bắt người dùng chờ các thao tác ghi bộ nhớ.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

5

## Slide 6

PHẦN B

Sessions · Bộ nhớ ngắn hạn

Chiếc hộp chứa một cuộc hội thoại: các sự kiện (events) và trạng thái (state) của phiên làm việc.

## Slide 7

SESSIONS

Một Session chứa những gì?
Một session (bộ nhớ ngắn hạn) là một cuộc hội thoại liên tục, giới hạn trong một người dùng.

Events (danh sách messages)

State (vùng nhớ tạm)

user đầu vào của người dùng (text/ảnh/audio)

Giỏ hàng các mục trong shopping cart

assistant phản hồi của trợ lý

Form các field đã thu thập được

tool_call agent quyết định dùng công cụ

Tính toán các kết quả trung gian

tool_output kết quả trả về của công cụ

Tạm thời mọi thứ chỉ thuộc hội thoại này

Events chỉ được THÊM vào (append-only). State thì CÓ THỂ THAY ĐỔI (mutable).

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

7

## Slide 8

SESSIONS

Hình hài quen thuộc (The Familiar Shape)
Bạn đã thấy cấu trúc này trong "API & Provider Landscape":
from litellm import completion
events = [
{"role": "system",
"content": "You are a helpful assistant."},
{"role": "user",
"content": "What's the capital of France?"},
{"role": "assistant", "content": "Paris."},
{"role": "user",
"content": "And its population?"},
]
response = completion(model="gpt-4o", messages=events)

Đây là nửa "events" của session. Nửa "state" (giỏ hàng, field form, kết quả trung gian) nằm song song — do code của bạn quản lý, không phải LLM.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

8

## Slide 9

SESSIONS

Stateless Runtime → Persistent Store
Trong production, tiến trình agent thường stateless (container khởi động lại, request được cân bằng tải). Session phải được lưu ở nơi bền vững.

Lượt N

Agent

Session Store

request đến

stateless

Redis / Postgres
load events + state · append event · call LLM · reply

Managed services (LangGraph checkpoints, Vertex Agent Engine Sessions) hay Postgres tự quản đều đóng vai trò này. Framework chỉ là chi tiết triển
khai — khái niệm mới là điều quan trọng.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

9

## Slide 10

SESSIONS

Session: một cài đặt tối giản
class Session:
def __init__(self, session_id: str, store):
self.session_id = session_id
self.store = store # any KV-style backend
# — Events (append-only) —
def events(self) -> list[dict]:
return self.store.get(f"{self.session_id}:events", default=[])
def append(self, event: dict) -> None:
events = self.events()
events.append(event)
self.store.set(f"{self.session_id}:events", events)
# — State (mutable scratchpad) —
def get_state(self, key: str, default=None):
state = self.store.get(f"{self.session_id}:state", default={})
return state.get(key, default)
def set_state(self, key: str, value) -> None:
state = self.store.get(f"{self.session_id}:state", default={})
state[key] = value
self.store.set(f"{self.session_id}:state", state)

Thứ tự xác định (Deterministic Order): các lượt đồng thời phải được tuần tự hoá — sự kiện sai thứ tự làm hỏng hội thoại. Dùng transactional writes
hoặc khoá theo từng session.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

10

## Slide 11

SESSIONS

Bảo mật Session
Một session có thể chứa bất cứ thứ gì người dùng gõ vào — tên, email, số tài khoản, câu chuyện cá nhân.

Mối lo (Concern)

Thực hành (Practice)

Strict isolation

Mỗi lần đọc đều kiểm tra session.owner == request.user (ACLs)

PII redaction

Che thông tin cá nhân TRƯỚC khi ghi vào store, không chỉ trước khi hiển thị

Audit log

Ghi lại ai đã đọc gì, khi nào

Guardrails (Input & Output Defense) chỉ che PII ở đầu ra. Session cũng cần che PII ngay khi GHI — một log session bị lộ sẽ phơi bày lại tất cả.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

11

## Slide 12

PHẦN C

Quản lý ngữ cảnh dài

Vì sao cửa sổ ngữ cảnh vừa tốn kém vừa giới hạn hiệu năng — và các chiến lược giữ payload gọn nhẹ.

## Slide 13

LONG CONTEXT

Cửa sổ ngữ cảnh & hoá đơn API
128K context ≠ 128K tokens miễn phí
Mỗi token trong cửa sổ ngữ cảnh đều bị TÍNH PHÍ ở MỖI request — cả phần lịch sử bạn gửi lẫn phần phản hồi nhận về.
Trực giác về KV-cache API lưu cache biểu diễn toán học của các token trước nên mỗi từ mới sinh
ra rất rẻ. Nhưng cache nằm trong bộ nhớ GPU — và cửa sổ ngữ cảnh chính là giới hạn kích thước
của nó.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

Độ dài ngữ cảnh

Token xử lý (= chi phí)

1K tokens

1×

8K tokens

8×

128K tokens

128×

13

## Slide 14

LONG CONTEXT

Needle in a Haystack — tìm kim đáy bể
Nhồi nhiều ngữ cảnh không có nghĩa model dùng được hết — khả năng truy hồi giảm theo độ dài.

Lost in the Middle

(Liu et al., 2023) LLM thường bỏ qua các dữ kiện bị
chôn ở GIỮA ngữ cảnh.

Recall giảm dần

Ngữ cảnh càng dài, khả năng truy hồi thông tin càng
giảm.

Vị trí quyết định

Đặt thông tin quan trọng ở ĐẦU hoặc CUỐI ngữ
cảnh.

Truy hồi là "trần trên": nếu model không truy hồi được, nó cũng không thể suy luận về dữ kiện đó. Hỏi model suy luận trên nhiều dữ kiện còn khó hơn
cả việc tìm ra chúng.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

14

## Slide 15

LONG CONTEXT

Các đòn bẩy tối ưu ngữ cảnh
Vì chi phí và hiệu ứng "Lost in the Middle", ta cần chiến lược giữ payload gọn nhẹ.

History Compaction

Context Pruning (RAG)

Real-Time Cost Tracking

Thu gọn hoặc tóm tắt lịch sử hội thoại (sliding
window, recursive summarization).

Lọc tri thức truy hồi để chỉ gửi các đoạn liên quan,
không gửi cả tài liệu.

Dùng usage tracking của litellm (vd completion_cost)
để theo dõi chi phí API theo thời gian thực.

Theo dõi chi phí ngay trong lúc phát triển giúp phát hiện sớm những lượt "ngốn token" trước khi lên production.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

15

## Slide 16

LONG CONTEXT

Chiến lược nén lịch sử
Chiến lược

Cách làm

Đánh đổi

Sliding window (last N)

Giữ N lượt gần nhất, bỏ phần còn lại

Đơn giản, có thể mất ngữ cảnh đầu

Token truncation

Giữ message mới nhất đến ngưỡng token

Giữ tính mới, cắt cứng

Recursive summarization

LLM tóm tắt lượt cũ, chèn tóm tắt lên đầu

Giữ ý nghĩa, tốn thêm 1 lời gọi LLM

Hybrid

Tóm tắt phần cũ + nguyên văn phần mới

Chất lượng tốt nhất, phức tạp nhất

Thực tế — Hermes: context_compressor tóm tắt các lượt ở GIỮA, giữ nguyên đầu và cuối. Chính là ứng dụng của "Lost in the Middle": nén ở nơi
model ít chú ý nhất.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

16

## Slide 17

LONG CONTEXT

Sliding Window (đơn giản)
def trim_to_last_n(events: list[dict], n: int = 10) -> list[dict]:
"""Keep system message + last n turns."""
system = [e for e in events if e["role"] == "system"]
rest
= [e for e in events if e["role"] != "system"]
return system + rest[-n:]
# Use during context preparation, not when storing
context = trim_to_last_n(session.events(), n=10)
response = completion(model="gpt-4o", messages=context)

Cắt gọn PAYLOAD, không cắt STORE: lưu trữ thì rẻ, token thì đắt. Hãy giữ toàn bộ lịch sử phiên trong store — chỉ nén phần bạn GỬI cho model.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

17

## Slide 18

LONG CONTEXT

Recursive Summarization
SUMMARIZE_PROMPT = """Summarize this conversation.
Preserve facts, decisions, and open questions."""
def compact(events: list[dict], keep_recent: int = 6) -> list[dict]:
if len(events) <= keep_recent:
return events
old, recent = events[:-keep_recent], events[-keep_recent:]
summary = completion(
model="gpt-4o-mini", # cheap model is fine for summaries
messages=[
{"role": "system", "content": SUMMARIZE_PROMPT},
{"role": "user",
"content": str(old)},
],
).choices[0].message.content
return [{"role": "system", "content": f"Earlier conversation summary:\n{summary}"}] + recent

Chạy BẤT ĐỒNG BỘ giữa các lượt. Lượt kế tiếp chỉ việc đọc bản nén đã cache sẵn.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

18

## Slide 19

LONG CONTEXT

Khi nào nên nén?
Trigger

Kích hoạt khi

Hợp với

Count-based

Số token / số lượt vượt ngưỡng

Tải đột biến, dễ dự đoán

Time-based

Người dùng rảnh sau N phút

Agent tư vấn chạy dài

Event-based

Hoàn thành một tác vụ con / chủ đề

Agent hướng tác vụ

Mặc định dùng Count-Based: dễ cài nhất, "đủ tốt" cho hầu hết agent. Chỉ thêm độ phức tạp khi có dữ liệu chứng minh cần thiết.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

19

## Slide 20

LONG CONTEXT

Vượt khỏi nén: ngữ cảnh như một môi trường
Nén và cắt tỉa VỨT BỚT ngữ cảnh để né "Lost in the Middle". Một hướng tiên phong lật ngược vấn đề: GIỮ LẠI tất cả, và để model truy vấn nó bằng code.

Recursive Language Models (RLMs) — thay vì nhồi một prompt khổng lồ vào transformer:
Toàn bộ prompt được nạp như một BIẾN trong Python REPL — là một phần của môi trường, không phải cửa sổ attention.
LLM gốc viết code để kiểm tra nó — lọc regex, chia khối, cắt lát — để tìm phần quan trọng.
Gọi đệ quy các sub-LLM trên những lát đó rồi tổng hợp câu trả lời của chúng.

Đánh đổi: kém hơn với input ngắn · chi phí dao động cao · chậm hơn · model chưa được huấn luyện cho cách này. Cùng một từ "context", hai triết lý trái
ngược.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

20

## Slide 21

LONG CONTEXT

Prefix Stability — luật vàng của cache
KV cache so khớp TỪ ĐẦU và dừng ở điểm khác biệt đầu tiên: muốn "hit" thì prefix phải GIỐNG HỆT từng byte so với lượt trước. Vị trí đặt nội dung quan trọng ngang
với lượng nội dung.

Vị trí

Chứa gì

Khi thay đổi

Stable prefix

system prompt, bộ nhớ bền, danh sách tool

Được cache — tái dùng mỗi lượt

Volatile tail

lượt mới nhất, dữ liệu truy hồi tươi

Mã hoá lại mỗi lượt (rẻ — vì nhỏ)

Đổi một token ở đầu (hoán vị bộ nhớ, sắp xếp lại tool) → MỌI token phía sau phải tính lại ở full cost. Đòn bẩy: giữ nội dung dễ đổi ở CUỐI, coi
prefix là "đóng băng".

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

21

## Slide 22

LONG CONTEXT

Đổi model giữa chừng làm vỡ cache
Dropdown "Opus để lập kế hoạch, Sonnet để thực thi" nhìn thì miễn phí — nhưng KV cache gắn với từng provider & model, nên lượt đầu sau khi đổi phải trả full chi phí
ngữ cảnh.

Mặt chi phí

Cùng model

Lượt đầu sau khi đổi

KV cache

Hit

Miss — nạp lại toàn bộ

Hình dạng tool-call trong lịch sử

Đúng phân phối

Lệch phân phối (OOD)

Độ trễ token đầu tiên

Thấp

Cao

Rủi ro gọi lại tool của model khác

Không

Có thật

Khuyến nghị: dùng MỘT model suốt một hội thoại trừ khi có lý do cụ thể. Nếu buộc phải đổi, chèn system note: "Bạn vừa tiếp quản từ model khác —
một số tool call trong lịch sử không phải của bạn, đừng gọi lại." (Cursor dùng cách này).

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

22

## Slide 23

PHẦN D

Memory · Bộ nhớ dài hạn

Vượt khỏi một phiên: tri thức được chắt lọc, tồn tại xuyên suốt mọi cuộc hội thoại của người dùng.

## Slide 24

MEMORY

Session khác Memory thế nào?

Session (ngắn hạn)

Memory (dài hạn)

Một hội thoại duy nhất

Xuyên suốt mọi hội thoại của người dùng

Sự kiện thô nguyên văn (verbatim)

Đã chắt lọc tri thức đã xử lý

Log chỉ thêm append-only

Được quản lý tạo, cập nhật, xoá

Sống & chết cùng cuộc hội thoại

Bền bỉ qua nhiều phiên, mãi mãi (hoặc đến khi bị dọn)

Session là chiếc bàn làm việc bừa bộn trong lúc làm dự án. Memory là tủ hồ sơ bạn sắp xếp vào khi dự án đã xong.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

24

## Slide 25

MEMORY

Memory mở ra những gì?

Personalization
Ghi nhớ sở thích, lịch sử, mục tiêu của người dùng.

Tự cải thiện
Ghi lại chiến lược nào đã hiệu quả (procedural memory).

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

Giảm tải ngữ cảnh
Chắt lọc 50 phiên thành 10 dữ kiện cô đọng.

Cross-user insight
Tín hiệu tổng hợp, ẩn danh trên toàn bộ người dùng.

25

## Slide 26

MEMORY

Hai loại Memory
Mượn từ khoa học nhận thức (cognitive science):

Loại

Trả lời

Ví dụ

Declarative

"Cái gì?" (What)

"User prefers window seats."

Procedural

"Như thế nào?" (How)

"When booking flights, search direct first, fall back to one-stop."

Hầu hết hệ memory hiện nay xử lý declarative memory. Procedural là biên giới mới — sẽ quay lại ở Phần F.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

26

## Slide 27

MEMORY

Phạm vi Memory (Scope)
Bộ nhớ này mô tả AI?

Phạm vi

Ví dụ

Dùng cho

User

"User prefers Arabic responses"

Cá nhân hoá (phổ biến nhất)

Application

"Project codename ATLAS = Q4 launch"

Dữ kiện dùng chung cho mọi user

Cô lập nghiêm ngặt mặc định: memory phạm vi User không bao giờ được rò rỉ giữa các user. Memory phạm vi Application phải được làm sạch mọi
PII.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

27

## Slide 28

MEMORY

Các dạng tổ chức Memory
Ba hình thái phổ biến — mỗi dạng có cách tra cứu riêng.

Collection

Nhiều dữ kiện nhỏ, độc lập.
Tra cứu: tìm kiếm tương đồng ngữ nghĩa (như trong
RAG).

Structured Profile

Một bản ghi, nhiều cặp key-value.
Tra cứu: tra trực tiếp theo key hoặc field.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

Rolling Summary

Một tài liệu ngôn ngữ tự nhiên, liên tục được cập
nhật/viết lại.
Tra cứu: chèn cả tài liệu vào ngữ cảnh.

28

## Slide 29

MEMORY

Memory được lưu ở đâu?
Vẫn là những họ lưu trữ bạn đã thấy trong RAG — ở đây ta tập trung vào điểm khác biệt của nội dung memory.

Lưu trữ

Điểm mạnh

Điểm yếu

Vector DB

Tương đồng ngữ nghĩa ("thứ gần với X về khái niệm")

Không suy luận quan hệ

Knowledge graph

"User → works_at → Company → in → City"

Schema nặng, dựng chậm

Hybrid

Node đồ thị được nhúng thành vector

Nhiều bộ phận hơn

Cùng công cụ như RAG. Chỉ khác ở NỘI DUNG và cách CẬP NHẬT.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

29

## Slide 30

PHẦN E

The Memory Pipeline

Quy trình ba bước biến hội thoại thô thành bộ nhớ hữu ích: trích xuất → hợp nhất → truy hồi.

## Slide 31

MEMORY PIPELINE

Sinh Memory = ETL điều khiển bởi LLM

extract

Session
events

new

CREATE

contradicts

DELETE

compare

Raw
memories

Consolidate

Memory
Store
refines

UPDATE

LLM quyết định: điều gì ĐÁNG nhớ, và nó TƯƠNG TÁC thế nào với những gì ta đã biết?

Tiền thân quan trọng — MemGPT (Packer et al., 2023): coi bộ nhớ LLM như phân trang ngữ cảnh ảo kiểu hệ điều hành. Bộ ba extract → consolidate
→ retrieve bám sát hơn với Generative Agents (Park et al., 2023).

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

31

## Slide 32

MEMORY PIPELINE

Extraction — trích xuất
Lọc tín hiệu ra khỏi nhiễu.
from pydantic import BaseModel
class ExtractionResult(BaseModel):
facts: list[str]
EXTRACT_PROMPT = """Read the conversation. Extract only durable facts about the user that
would be useful in a future session: preferences, goals, constraints, key context.
Ignore: greetings, jokes, transient state, restated facts."""
def extract(events: list[dict]) -> list[dict]:
response = completion(
model="gpt-4o",
messages=[
{"role": "system", "content": EXTRACT_PROMPT},
{"role": "user",
"content": str(events)},
],
response_format=ExtractionResult, # ← Pass the Pydantic schema
)
parsed = ExtractionResult.model_validate_json(response.choices[0].message.content)
return [f.fact for f in parsed.facts]

"Có ý nghĩa" là tuỳ ứng dụng: coach sức khoẻ trích tâm trạng; agent hỗ trợ trích mã ticket. Hãy tuỳ biến prompt.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

32

## Slide 33

MEMORY PIPELINE

Consolidation — hợp nhất
Đối chiếu các trích xuất mới với những gì đã lưu.
CONSOLIDATE_PROMPT = """Existing memories: {existing}
New extracted facts: {new}
For each new fact, decide:
- CREATE if novel
- UPDATE <id> if it refines an existing memory
- DELETE <id> if it contradicts and supersedes one
Return JSON list of operations."""

Thao tác

Kích hoạt khi

CREATE

Chủ đề hoàn toàn mới

UPDATE

Cùng chủ đề, chi tiết hơn

DELETE

Mâu thuẫn trực tiếp

Không có consolidation: bạn chỉ có một log nhiễu, đầy mâu thuẫn của mọi dữ kiện từng được nhắc — còn tệ hơn là không có memory nào.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

33

## Slide 34

MEMORY PIPELINE

Khi nào sinh Memory?
Chiến lược

Chi phí

Độ tươi

Every turn

Cao nhất

Mới nhất

Every N turns

Trung bình

Trễ N lượt

At session end

Thấp nhất

Một mẻ mỗi phiên

Memory-as-a-tool

Linh hoạt

Agent tự quyết — linh hoạt nhất

Mặc định: cuối phiên, chạy nền. Dùng memory-as-a-tool khi muốn agent tự quyết ("người dùng vừa nói hãy nhớ điều này").

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

34

## Slide 35

MEMORY PIPELINE

Memory-as-a-Tool — bộ nhớ như một công cụ
Phơi bày thao tác ghi bộ nhớ thành một công cụ (tool) để agent tự gọi.

def remember(fact: str, scope: str = "user") -> dict:
"""Persist a durable fact about the user.
Use when the user says 'remember', or when they share a stable
preference, goal, or constraint worth recalling later."""
memory_store.upsert(user_id=current_user, fact=fact, scope=scope)
return {"status": "ok"}
agent_tools = [search, calculate, remember]

# add to ReactAgent's toolkit

Agent quyết định thời điểm ghi nhớ — linh hoạt nhưng cần prompt rõ ràng để tránh nhớ quá nhiều hoặc quá ít.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

35

## Slide 36

MEMORY PIPELINE

Memory Provenance — nguồn gốc bộ nhớ
Theo dõi mỗi bộ nhớ đến từ đâu.
Nguồn (Source)

Độ tin cậy (Trust)

Bootstrapped (CRM, form đăng ký)

Cao nhất — giải quyết cold-start

User explicit ("nhớ ngày kỷ niệm của tôi là...")

Cao

User implicit (suy ra từ hội thoại)

Trung bình

Tool output (API response đã cache)

Thấp — nhanh lỗi thời

Khi các nguồn xung đột: tin-cậy-cao-nhất + mới-nhất thắng. Không có provenance thì không thể giải quyết xung đột.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

36

## Slide 37

MEMORY PIPELINE

Retrieval — truy hồi bộ nhớ
RAG xếp hạng truy hồi chỉ theo relevance. Memory cần thêm hai chiều (Recency, Importance) — bộ ba của Generative Agents (Park et al., 2023).

Chiều

Hỏi gì

Relevance

Bộ nhớ này có liên quan chủ đề của lượt hiện tại không?

Recency

Bộ nhớ được ghi lại gần đây đến mức nào?

Importance

Bộ nhớ quan trọng đến đâu tại thời điểm sinh ra?

score = 0.6 * relevance + 0.2 * recency + 0.2 * importance

# Weights are starting points, tune them.

Đưa cả ba về cùng thang đo trước: dùng Min-max normalization để chuẩn hoá từng thành phần trên tập ứng viên, rồi mới áp trọng số.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

37

## Slide 38

MEMORY PIPELINE

Bộ nhớ truy hồi được đưa vào đâu?
Hai lựa chọn vị trí, với đánh đổi khác nhau.

System prompt

Dialogue injection / tool

Uy quyền cao luôn hiện diện

Chỉ khi liên quan chèn giữa hội thoại như kết quả tool

Rủi ro có thể chi phối quá mức ("mọi thứ đều về đồ ăn")

Ít chi phối hơn rủi ro over-influence thấp

Hợp với dữ kiện toàn cục ổn định (profile)

Rủi ro model có thể tưởng đó là lời người dùng nói

Hybrid: dữ kiện toàn cục ổn định (profile) đặt ở system prompt; dữ kiện tình huống (episodic) thì truy hồi khi cần.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

38

## Slide 39

PHẦN F

Procedural Memory

Bộ nhớ quy trình: agent tự cải thiện qua kinh nghiệm, không cần huấn luyện lại trọng số.

## Slide 40

PROCEDURAL MEMORY

Procedural ≠ Declarative

Declarative

Procedural

Lưu gì (Stores)

Dữ kiện (facts)

Chiến lược / playbook

Nguồn (Source)

Điều người dùng nói

Điều đã hiệu quả ở các lần chạy trước

Dùng (Use)

"Chèn vào ngữ cảnh làm bằng chứng"

"Theo cách tiếp cận này cho các tác vụ kiểu X"

Declarative nhớ "cái gì"; Procedural nhớ "làm thế nào". Procedural là biên giới mới của hệ memory hiện đại.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

40

## Slide 41

PROCEDURAL MEMORY

Vòng lặp tự cải thiện
Extract winning
success

strategy

Agent attempt

Outcome

Procedural Memory

lần thử

kết quả

(playbook)

failure

Extract failure
mode

↑ retrieve relevant playbook

Mỗi lần chạy thành công khiến agent giỏi hơn một chút ở lần sau — mà không cần huấn luyện lại bất kỳ trọng số nào.

Cảnh báo: entry procedural cũng do LLM sinh ra — một playbook tồi sẽ tồn tại và đầu độc mọi lần chạy sau. Luôn chấm điểm, đánh version, và chỉ cho
ghi khi vượt ngưỡng tỷ lệ thành công; agent "tự cải thiện" mà ghi vô điều kiện thường trôi dạt chứ không học.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

41

## Slide 42

PROCEDURAL MEMORY

Fine-Tuning vs Procedural Memory
Fine-Tuning

Procedural Memory

Cơ chế

Cập nhật trọng số model

Chèn playbook vào prompt

Thiết lập

Chậm, offline, cần dữ liệu có nhãn

Nhanh, online, tự chủ

Khả năng hoàn tác

Khó

Dễ (chỉ cần xoá memory)

Tuỳ biến theo user

Tốn kém

Miễn phí

In-Context Learning thắng cho cá nhân hoá: fine-tuning hợp với thay đổi hành vi toàn cục; procedural memory hợp khi cách làm "đúng" thay đổi theo
từng user, từng tác vụ, từng tuần.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

42

## Slide 43

PHẦN G

Production & Đánh giá

Điều gì thay đổi khi lên quy mô: xử lý bất đồng bộ, bảo mật, và đo lường hiệu quả thực sự.

## Slide 44

PRODUCTION

Async Pipeline — không chặn người dùng

Agent reply
trả lời ngay

non-blocking →

Memory Service
chạy nền

Extract

Consolidate

Memory
Store

User

Không bao giờ chặn người dùng để ghi bộ nhớ: sinh memory tốn một lời gọi LLM. Chặn phản hồi để chờ nó sẽ thêm 1–3 giây trễ thuần mà người dùng
chẳng được lợi gì.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

44

## Slide 45

PRODUCTION

Các mối lo khi lên Production
Mối lo

Làm gì

Concurrency

Optimistic locking cho mỗi cập nhật memory; đưa phần sinh nặng vào hàng đợi

Failure handling

Retry với exponential backoff; dead-letter cho lỗi lặp lại

Multi-region

Memory store cần replication — consolidation đòi hỏi đọc nhất quán

Privacy

ACL theo user; che PII trước khi lưu; cho opt-out; tôn trọng delete-on-request (xoá có mục tiêu kiểu GDPR)

Memory poisoning

Input độc → "fact" bị trích → đầu độc các lượt sau. Làm sạch ngay khi ghi

Embedding drift

Vector cũ lỗi thời nếu đổi embedding model — đánh version embedder, re-embed khi nâng cấp

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

45

## Slide 46

ĐÁNH GIÁ

Đo "độ nâng", không đếm số dữ kiện

Đo bằng task-success lift

Ablation vs A/B Testing

Tái dùng eval của RAG Extraction chấm như generation (precision/recall);
Retrieval chấm như RAG (Recall@K, latency)

Chứng minh một lần memory không miễn phí (token, trễ, poisoning,
over-influence)

Nhưng đó là chỉ báo dẫn câu hỏi chính: memory có thay đổi KẾT QUẢ
không?

Ablation on/off phát lại golden sessions với pipeline bật vs tắt

Thước đo đầu đo bằng độ nâng tỷ lệ thành công tác vụ — không phải
đếm số fact

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

Sau đó A/B config vị trí chèn, trọng số recency/importance, nhịp trích
xuất

46

## Slide 47

TỔNG KẾT

Những điểm mấu chốt
1

5
LLM là stateless. Context Engineering là bộ môn lắp đúng payload cho MỖI lượt.

2

6
Session = một hội thoại, events + state, lưu ở store bền vững.

3

4

Cửa sổ ngữ cảnh vừa tốn kém vừa giới hạn hiệu năng — hãy chiến lược về thứ
bạn gửi.

Memory = xuyên phiên, đã chắt lọc. Declarative cho dữ kiện, procedural cho
playbook.

Memory pipeline = extract → consolidate (CREATE/UPDATE/DELETE) → store
→ retrieve.

7
Luôn async, luôn cô lập, luôn được đánh giá.

Nén thứ bạn GỬI, không nén thứ bạn LƯU (sliding window, token cap, recursive
summary).

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

47

## Slide 48

THAM KHẢO

Further Reading & Foundational Research
Context Engineering: Sessions & Memory — Kimberly Milam & Antonio Gulli, Google, Nov 2025
Generative Agents (Park et al., 2023) — memory streams và scoring (relevance/recency/importance)
MemGPT (Packer et al., 2023) — kiến trúc "LLMs as OS" cho agent có trạng thái
Reflexion & Voyager (2023) — nền tảng cho agent tự cải thiện và procedural memory
Recursive Language Models (Zhang, Kraska & Khattab, 2025) — coi ngữ cảnh dài như môi trường điều hướng được

Tooling: LangGraph (state-as-session) · Vertex Agent Engine (Sessions & Memory Bank, managed) · Mem0, Zep (open memory managers)

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

48

## Slide 49

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO · CONTEXT ENGINEERING

Q&A
Hỏi đáp · Thảo luận

Các kỹ thuật lập trình trong Trí tuệ nhân tạo · Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
