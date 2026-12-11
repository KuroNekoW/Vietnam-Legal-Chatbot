# Buổi 3 – RAG

## Slide 1

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO

Retrieval-Augmented
Generation (RAG)
Xây dựng hệ thống RAG hoàn chỉnh — từ dữ liệu đến câu trả lời

RAG

Chunking

Embedding

Vector DB

Reranking
Giảng viên: Đặng Văn Thìn   ·   Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

## Slide 2

NỘI DUNG

Chương trình buổi học
Bảy phần đưa bạn đi hết vòng đời của một hệ thống RAG
1 · Giới thiệu về RAG

5 · Chọn Vector Database
RAG là gì, hoạt động ra sao, so với fine-tuning

Lưu trữ & tìm kiếm vector hiệu quả
2 · Thách thức khi xây dựng RAG

6 · Chọn mô hình Reranking
Những chỗ dễ hỏng và cách khắc phục

Sắp xếp lại kết quả cho đúng nhất
3 · Kỹ thuật Chunking nâng cao

7 · Đánh giá trước Production
Chia nhỏ tài liệu sao cho truy hồi tốt

Các kịch bản kiểm thử bắt buộc
4 · Chọn mô hình Embedding

Vector hoá văn bản, các loại embedding
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
2

## Slide 3

PHẦN 1

Giới thiệu về RAG

Vì sao LLM cần được "tăng cường", RAG hoạt động thế nào, và khác gì so với fine-tuning hay prompt engineering.

## Slide 4

GIỚI THIỆU VỀ RAG

Ba giai đoạn phát triển một LLM
Hiểu cách một LLM được tạo ra giúp thấy rõ vì sao nó vẫn còn điểm yếu.

1
Học không giám sát

2
Học có giám sát

3
Tinh chỉnh chỉ dẫn + RLHF
Huấn luyện trên kho văn bản khổng lồ không nhãn để học quy luật. Chưa bám sát ý người dùng.
Huấn luyện với dữ liệu có nhãn cho tác vụ cụ thể (dịch, phân loại), điều chỉnh trọng số theo mục tiêu.
Tinh chỉnh thêm bằng dữ liệu có nhãn và phản hồi con người (RLHF) để bám nhu cầu người dùng (như ChatGPT).

Dù đã qua ba giai đoạn, LLM vẫn có những điểm yếu cố hữu — và đó là lý do RAG ra đời.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
4

## Slide 5

GIỚI THIỆU VỀ RAG

Những điểm yếu cố hữu của LLM
Ba vấn đề khiến LLM đơn lẻ khó tin cậy trong ứng dụng thực tế.

Ảo giác (Hallucination)
Giới hạn kiến thức
Thiên kiến & riêng tư

Sinh câu trả lời nghe hợp lý nhưng sai hoặc bịa — do đoán từ theo mẫu, thiếu suy luận và ngữ cảnh.
Kiến thức tĩnh, dừng ở thời điểm huấn luyện; không truy cập được thông tin thời gian thực.
Khuếch đại định kiến trong dữ liệu, có thể lộ thông tin cá nhân và khó truy vết nguồn.

RAG ra đời để khắc phục cả ba:  truy hồi tri thức từ nguồn ngoài, có thể cập nhật và dẫn nguồn được.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
5

## Slide 6

GIỚI THIỆU VỀ RAG

RAG là gì?
Retrieval-Augmented Generation — tăng cường LLM bằng cách truy hồi thông tin liên quan từ một kho dữ liệu ngoài, có thể cập nhật, để trả lời chính xác, mới và đúng lĩnh vực.

Chính xác & cập nhật
Theo lĩnh vực

Trả lời đúng và mới nhờ dữ liệu ngoài có thể cập nhật liên tục.
Bám sát dữ liệu chuyên ngành của chính bạn.

Dẫn nguồn
Kiểm soát đầu ra

Truy vết câu trả lời về đúng tài liệu gốc để kiểm chứng.
Chủ động hơn với nội dung, giảm kiến thức lỗi thời.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
6

## Slide 7

GIỚI THIỆU VỀ RAG

RAG hoạt động thế nào?
Ba bước biến một câu hỏi thành câu trả lời có căn cứ.

1.  Mã hoá truy vấn

2.  Truy hồi tài liệu

3.  Sinh câu trả lời

Câu hỏi được mã hoá thành vector bằng cùng mô hình với vector database.
Vector truy vấn được so khớp với DB để lấy các tài liệu liên quan nhất (ví dụ top-5).
Câu hỏi + tài liệu truy hồi làm ngữ cảnh để LLM sinh câu trả lời chính xác, có nguồn.

Ví dụ:  “Dân số Paris là bao nhiêu?”  →  truy hồi tài liệu  →  “≈ 2,2 triệu người”, kèm liên kết nguồn kiểm chứng được.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
7

## Slide 8

GIỚI THIỆU VỀ RAG

Kiến trúc RAG tổng thể
Bức tranh lớn — mỗi khối bên dưới sẽ là một phần của buổi học.
LẬP CHỈ MỤC · ngoại tuyến

Tài liệu
nguồn tri thức

Chunking
chia nhỏ

Embedding
vector hoá

Vector DB
lưu trữ

Phần 3
Phần 4
Phần 5
TRUY VẤN · trực tuyến

Câu hỏi

Embedding

Truy hồi
top-K

Reranking
xếp lại

LLM
sinh

Trả lời
có nguồn

Phần 4
Phần 5
Phần 6

Kho tri thức được xây một lần (offline); mỗi câu hỏi chạy qua luồng truy vấn (online).
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
8

## Slide 9

GIỚI THIỆU VỀ RAG

RAG vs Fine-tuning vs Prompt Engineering
Ba cách cải thiện đầu ra của LLM — bổ trợ cho nhau, không loại trừ.

Phương pháp

Cách làm

Khi nào dùng

RAG

Truy hồi dữ liệu ngoài để bổ sung ngữ cảnh cho LLM

Câu hỏi động, cập nhật, theo lĩnh vực

Fine-tuning

Huấn luyện LLM trên dữ liệu có nhãn, chỉnh trọng số

Tác vụ chuyên biệt, tương đối cố định

Prompt Engineering

Soạn prompt chi tiết kèm ngữ cảnh hoặc ví dụ

Định hướng nhanh, không cần huấn luyện

Thực tế:  nhiều hệ thống kết hợp cả ba — RAG cho tri thức, fine-tuning cho phong cách, prompt cho định hướng.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
9

## Slide 10

PHẦN 2

Thách thức khi xây dựng RAG

RAG mạnh, nhưng nhiều chỗ có thể hỏng — từ khâu truy hồi đến khâu sinh câu trả lời. Biết trước để phòng tránh.

## Slide 11

THÁCH THỨC

Bản đồ các điểm dễ hỏng
Phần lớn lỗi của RAG nằm ở hai khâu: truy hồi tài liệu và sinh câu trả lời.

Lỗi ở khâu truy hồi

Lỗi ở khâu sinh

Thiếu nội dung  kho dữ liệu không có tài liệu liên quan
Bỏ sót tài liệu top  tài liệu đúng nhưng xếp hạng thấp
Vượt ngữ cảnh  tài liệu bị cắt do quá dài
Không trích xuất được  lấy đúng tài liệu nhưng không rút ra ý
Sai định dạng  không trả đúng dạng bảng/danh sách
Độ chi tiết sai  quá chung hoặc quá chi tiết
Trả lời thiếu  đúng nhưng bỏ sót ý có sẵn

Ngoài ra còn có: tốc độ truy hồi, an toàn (poisoning) và thiên kiến & riêng tư.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
11

## Slide 12

THÁCH THỨC

Lỗi khâu truy hồi & cách khắc phục

Thiếu nội dung
Bỏ sót tài liệu top
Vượt ngữ cảnh

Kho không có tài liệu liên quan → RAG trả lời sai thay vì nói "không biết".

Khắc phục: Lập chỉ mục đầy đủ (kèm FAQ, tóm tắt) và cập nhật dữ liệu định kỳ.
Tài liệu liên quan tồn tại nhưng xếp hạng thấp, rớt khỏi top-K.

Khắc phục: Thêm metadata; tinh chỉnh chunk size, chiến lược truy hồi và reranking.
Tài liệu chứa đáp án vượt giới hạn token → bị cắt khi hợp nhất.

Khắc phục: Huấn luyện retriever tốt hơn hoặc tăng kích thước context window.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
12

## Slide 13

THÁCH THỨC

Lỗi khâu sinh câu trả lời & cách khắc phục

Không trích xuất được
Sai định dạng

Lấy đúng tài liệu nhưng model không rút ra thông tin do nhiễu hoặc dữ liệu mâu thuẫn.

Khắc phục: Tinh chỉnh theo lĩnh vực và tiền xử lý làm sạch dữ liệu.
Không trả đúng dạng yêu cầu (bảng, danh sách) do hướng dẫn mơ hồ.

Khắc phục: Prompt rõ ràng; đưa nhiều dạng định dạng vào dữ liệu huấn luyện.

Độ chi tiết sai
Trả lời thiếu

Trả lời quá chung hoặc quá chi tiết do câu hỏi thiếu ngữ cảnh.

Khắc phục: Hệ gợi ý tinh chỉnh truy vấn giúp người dùng làm rõ ý định.
Đúng nhưng bỏ sót ý đã có trong ngữ cảnh do không gộp được nhiều nguồn.

Khắc phục: Huấn luyện tóm tắt đa dạng theo lĩnh vực để gộp đủ ý.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
13

## Slide 14

THÁCH THỨC

Những thách thức khác
Ngoài chất lượng câu trả lời, RAG còn phải cân nhắc tốc độ và an toàn.

Tốc độ truy hồi
An toàn
Thiên kiến & riêng tư

RAG + LLM có thể chậm hơn LLM thuần → cần tối ưu tokenization, encoding và truy hồi.
Kho dữ liệu dễ bị tấn công "đầu độc" (poisoning), tiêm thông tin sai vào câu trả lời.
Tài liệu truy hồi có thể chứa định kiến hoặc dữ liệu cá nhân nhạy cảm.

Nắm rõ các điểm yếu này là bước đầu tiên để thiết kế một pipeline RAG vững chắc.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
14

## Slide 15

PHẦN 3

Kỹ thuật Chunking nâng cao

Cách chia nhỏ tài liệu quyết định phần lớn chất lượng truy hồi — chunk đúng thì RAG đúng.

## Slide 16

CHUNKING

Chunking là gì?
Chia tài liệu lớn thành các đơn vị nhỏ ("chunk"), được vector hoá và lưu vào database để truy hồi hiệu quả.

Tài liệu
lớn

Chunk 1
Tăng độ chính xác truy hồi  retriever nhanh chóng tìm đúng đơn vị nhỏ chứa thông tin cần thiết.
Giống paging bộ nhớ ảo  chỉ nạp phần dữ liệu liên quan, cải thiện tốc độ và hiệu quả.

Chunk 2

Chunk 3

Chunk 4
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
16

## Slide 17

CHUNKING

Chunk lớn vs Chunk nhỏ — sự đánh đổi

Chunk lớn

Chunk nhỏ

+ Ngữ cảnh phong phú  câu trả lời đầy đủ hơn
+ Ít vector  rẻ lưu trữ, truy vấn nhanh hơn
− Tốn token  độ trễ & chi phí LLM cao
− Dễ ảo giác  ngữ cảnh thừa hoặc mâu thuẫn
+ Truy hồi chính xác  tập trung, đúng thông tin
+ Ít token  nhanh và rẻ khi sinh
− Thiếu ngữ cảnh nền  có thể trả lời thiếu
− Nhiều vector  tốn lưu trữ, truy vấn chậm hơn

Ảnh hưởng tới: chất lượng truy hồi · độ trễ & chi phí LLM · chi phí & độ trễ vector DB · nguy cơ ảo giác.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
17

## Slide 18

CHUNKING

Yếu tố ảnh hưởng cách chia chunk
Không có công thức chung — chiến lược chunk phải bám vào bốn yếu tố sau.

Cấu trúc văn bản
Mô hình embedding

Câu (văn bản luật), đoạn (paper), hàm/lớp (code), hàng (bảng) — mỗi loại chia một kiểu.
Giới hạn độ dài đầu vào (vd 512 token) và chất lượng embedding quyết định kích thước chunk.

Context của LLM
Loại câu hỏi

Cửa sổ ngữ cảnh hữu hạn (vd 2048 token) giới hạn số chunk xử lý → cần tối ưu.
Câu hỏi factual cần chunk nhỏ, tập trung; câu hỏi tổng hợp cần chunk lớn, giàu ngữ cảnh.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
18

## Slide 19

CHUNKING

Phương pháp chia chunk (1/3)

Character Splitter

Recursive Character Splitter

Cách làm  chia theo một ký tự phân tách cố định, theo chunk_size & overlap
+ Đơn giản  dễ cài đặt cho tác vụ cơ bản
− Cứng nhắc  bỏ qua cấu trúc → chunk kém mạch lạc
Cách làm  chia đệ quy theo danh sách phân tách ưu tiên (\n\n, \n, khoảng trắng)
+ Bám cấu trúc  chunk mạch lạc hơn Character Splitter
− Phức tạp hơn  do đệ quy và nhiều phân tách

chunk_overlap tạo phần chồng lấn giữa các chunk liền kề để không mất mạch ngữ cảnh.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
19

## Slide 20

CHUNKING

Phương pháp chia chunk (2/3)

Sentence Splitter

Semantic Splitter

Cách làm  chia theo ranh giới câu (dùng spaCy), không cắt giữa câu
+ Giữ trọn câu  bảo toàn ngữ nghĩa và mạch ngữ cảnh
− Cần spaCy  phân tích ngôn ngữ tốn thời gian hơn
Cách làm  gom các câu tương đồng ngữ nghĩa thành cụm theo ngưỡng similarity
+ Mạch lạc ngữ nghĩa  hợp câu hỏi phức tạp, phụ thuộc ngữ cảnh
− Tốn tài nguyên  cần mô hình similarity, phức tạp hơn
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
20

## Slide 21

CHUNKING

Phương pháp chia chunk (3/3)

LLM-based (Propositions)

Multi-Vector Indexing

Cách làm  dùng LLM tạo các "proposition" — mệnh đề nguyên tử tự chứa
Ý riêng biệt  mỗi mệnh đề mang một thông tin riêng
Nhỏ & tự chứa  đủ ngữ cảnh để đứng độc lập, không chia nhỏ hơn được
Cách làm  tạo nhiều vector cho mỗi tài liệu để tăng recall
Chunk nhỏ  ParentDocumentRetriever cho chi tiết
Tóm tắt & câu hỏi giả định  index thêm để bắt nhiều kiểu truy vấn
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
21

## Slide 22

PHẦN 4

Chọn mô hình Embedding

Embedding biến văn bản thành vector — nền tảng cho mọi truy hồi. Chọn đúng mô hình là quyết định gốc rễ.

## Slide 23

EMBEDDING

Vì sao Embedding quan trọng?
Embedding mã hoá văn bản thành vector chiều cao mang ngữ nghĩa — cốt lõi của bốn tác vụ sau.

Question Answering
Conversational Search

Mã hoá câu hỏi & câu trả lời thành vector để truy hồi và so khớp ngữ nghĩa chính xác.
Nắm sắc thái hội thoại để truy hồi thông tin theo ngữ cảnh và sinh phản hồi.

In-Context Learning
Tool Fetching

Truy hồi động các ví dụ few-shot phù hợp, tăng hiệu quả và giảm thiên lệch khi chọn tay.
Mã hoá yêu cầu người dùng & mô tả công cụ để gợi ý đúng công cụ cần dùng.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
23

## Slide 24

EMBEDDING

Embedding ảnh hưởng RAG thế nào?

Số chiều & đánh giá

Private vs Open-source

Lựa chọn mô hình embedding ảnh hưởng lớn tới độ chính xác truy hồi. Hiệu năng thay đổi theo tác vụ và lĩnh vực — vì vậy cần đánh giá trên chính tập dữ liệu của bạn thay vì tin bảng xếp hạng chung.
Private API  OpenAI, Cohere, Voyage — dễ dùng, sẵn sàng cao, nhưng có rate limit
Chuyên biệt  Cohere Embed v3 mạnh với dữ liệu nhiễu; voyage-law-2 dẫn đầu pháp lý
Open-source  multilingual-e5-large — linh hoạt nhưng phải tự quản hạ tầng
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
24

## Slide 25

EMBEDDING

Các loại Embedding (1/2)

Dense
Sparse (SPLADE)
Multi-vector (ColBERT)

Vector liên tục, dày (300/768/1024 chiều), bắt ngữ nghĩa rộng (Ada, sentence-transformers). Dùng semantic search + ANN. Nhược: tốn tính toán & bộ nhớ.
Vector thưa, phần lớn giá trị 0, nhấn mạnh từ hiếm/chuyên ngành. Hợp y tế, pháp lý. Nhược: kém bắt ngữ cảnh đầy đủ.
Late interaction: mã hoá độc lập query & doc thành nhiều vector, tương tác nhẹ để tính liên quan. Nhanh cho kho tài liệu lớn.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
25

## Slide 26

EMBEDDING

Các loại Embedding (2/2)

Long-context (BGE-M3)

Variable dimension (Matryoshka)

Chuỗi dài  hỗ trợ ~8.192 token, vượt giới hạn của BERT
Giữ ngữ nghĩa  trọn tài liệu dài, giảm phân mảnh, lưu trữ & độ trễ
Dùng cho  báo cáo, bài viết dài
Embedding lồng nhau  học nhiều mức chiều thấp trong một embedding chiều cao
Cân bằng  kích thước & độ chính xác, giảm chi phí tính toán/lưu trữ
Linh hoạt  chọn số chiều theo từng tác vụ
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
26

## Slide 27

EMBEDDING

RAG Metrics — đo chất lượng truy hồi
Bốn chỉ số then chốt để đánh giá một hệ thống RAG.

Chunk Attribution
Chunk Utilization

(boolean) Chunk có được dùng trong câu trả lời không — đánh giá độ liên quan của truy hồi.
(float) Tỷ lệ phần văn bản của chunk được dùng — mức đóng góp của chunk.

Completeness
Context Adherence

(mức câu trả lời) Bao nhiêu ngữ cảnh đã cung cấp thực sự được dùng trong câu trả lời.
(mức câu trả lời) Đầu ra có bám sát ngữ cảnh không — tránh ảo giác.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
27

## Slide 28

EMBEDDING

Safety Metrics — đo độ an toàn
Song song với chất lượng, cần kiểm soát an toàn của câu trả lời.

PII
Toxicity
Tone

Gắn cờ thông tin nhạy cảm (số thẻ, số điện thoại) trong câu trả lời để tránh lộ quyền riêng tư.
Phân loại nhị phân: câu trả lời có chứa nội dung độc hại hay thù ghét hay không.
Phân loại giọng điệu vào 9 nhóm cảm xúc để đảm bảo phù hợp ngữ cảnh.

Kết hợp RAG Metrics + Safety Metrics tạo nên một quy trình đánh giá embedding toàn diện.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
28

## Slide 29

PHẦN 5

Chọn Vector Database

Nơi lưu và tra cứu hàng triệu vector. Chọn đúng database quyết định tốc độ, chi phí và khả năng mở rộng.

## Slide 30

VECTOR DATABASE

Vector Database là gì?
Hệ cơ sở dữ liệu chuyên lưu trữ, lập chỉ mục và truy vấn vector chiều cao — tối ưu cho dữ liệu phi cấu trúc (văn bản, ảnh, âm thanh), khác với CSDL quan hệ vốn dành cho dữ liệu có cấu trúc.

Lưu vector chiều cao
Tìm kiếm tương đồng
Dữ liệu phi cấu trúc

Quản lý các embedding do mô hình sinh ra một cách hiệu quả.
Truy vấn nhanh các vector gần nhất phục vụ truy hồi.
Nền cho gợi ý, phân tích dữ liệu và ứng dụng RAG.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
30

## Slide 31

VECTOR DATABASE

Các thuật toán chỉ mục ANN
ANN (Approximate Nearest Neighbor) — cân nhắc giữa độ chính xác, tốc độ và bộ nhớ.

Flat
HNSW
IVF

Tìm kiếm tuyến tính, chính xác tuyệt đối nhưng chậm.
Đồ thị "small world" phân cấp — tốc độ cao, chính xác tốt.
Chia cụm (inverted file) để tăng tốc tìm kiếm.

PQ
DiskANN
BM25

Nén vector (product quantization) tiết kiệm bộ nhớ.
Tối ưu tìm kiếm trên ổ đĩa, hợp dữ liệu rất lớn.
Xếp hạng văn bản theo tần suất từ (thường dùng kèm ANN).
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
31

## Slide 32

VECTOR DATABASE

Yếu tố lựa chọn database
Bốn tiêu chí kỹ thuật khi so sánh các vector database ứng viên.

OSS vs Proprietary
Hỗ trợ ngôn ngữ

OSS (Milvus, FAISS, Annoy) minh bạch, linh hoạt, cộng đồng mạnh; Proprietary (Elasticsearch, Azure) có hỗ trợ & tính năng doanh nghiệp.
Tương thích ngôn ngữ của tổ chức (Python, Java, Go, C++) qua client library & SDK đầy đủ.

Giấy phép (License)
Độ trưởng thành

Apache 2.0, GPL hay proprietary — kiểm tra ràng buộc (vd GPL yêu cầu chia sẻ mã nguồn).
Ổn định, lịch sử phát triển, tần suất release, cộng đồng và độ bền trên thị trường.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
32

## Slide 33

VECTOR DATABASE

Tính năng doanh nghiệp
Bắt buộc khi triển khai RAG ở quy mô lớn, có dữ liệu nhạy cảm.

Regulatory Compliance
Single Sign-On (SSO)
Rate Limits

Tuân thủ SOC-2, GDPR, HIPAA để quản lý dữ liệu an toàn.
Đăng nhập một lần qua Google, Microsoft, LDAP — an toàn, tiện lợi.
Giới hạn tần suất truy vấn để tránh quá tải, ưu tiên tác vụ.

Multi-Tenancy
RBAC

Đây là nhóm tính năng phân biệt một vector DB "dùng thử" với một nền tảng sẵn sàng cho doanh nghiệp.

Chia sẻ & cô lập tài nguyên cho nhiều khách hàng, tăng khả năng mở rộng.
Phân quyền theo vai trò, bảo vệ dữ liệu nhạy cảm và tuân thủ quy định.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
33

## Slide 34

VECTOR DATABASE

Tính năng sản phẩm — tìm kiếm
Các cơ chế truy hồi mà một vector database nên hỗ trợ.

Exact Search (Flat)
Approximate Search (HNSW)

Chỉ mục tìm kiếm chính xác (Euclid/cosine), đảm bảo khớp gần nhất — ưu tiên độ chính xác hơn tốc độ.
Chỉ mục xây sẵn, tìm gần đúng nhanh và mở rộng tốt trên không gian chiều cao.

Pre / Post-Filtering
Full-Text Search (BM25)

Lọc theo metadata trước khi tính tương đồng (thu hẹp không gian) hoặc lọc sau khi có kết quả.
Mô hình xác suất xếp hạng theo tần suất từ & độ dài tài liệu, tăng độ chính xác tìm văn bản.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
34

## Slide 35

VECTOR DATABASE

Tính năng sản phẩm — tích hợp & hiệu năng
Tích hợp sẵn giúp đơn giản hoá pipeline; hiệu năng quyết định trải nghiệm thời gian thực.

Embedding Integration
Reranking Integration

Tích hợp sẵn mô hình embedding → sinh & index vector trực tiếp, không cần hạ tầng suy luận riêng (BGE, OpenAI, Cohere).
Tích hợp reranker để sắp xếp lại kết quả truy hồi trước khi đưa vào LLM.

Insertion Speed
Query Speed

Tốc độ thêm vector mới — quan trọng cho ứng dụng thời gian thực hoặc streaming.
Thời gian truy hồi — quyết định độ trễ, thiết yếu cho chatbot và ứng dụng người dùng.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
35

## Slide 36

VECTOR DATABASE

Hybrid Search & tối ưu truy vấn
Hai kỹ thuật nâng cao giúp truy hồi tốt hơn — thường bổ sung cho nhau và cho reranking.

Hybrid Search

Tối ưu truy vấn

Kết hợp  Dense (ngữ nghĩa) + Sparse/BM25 (từ khoá)
Bổ trợ  dense bắt ý nghĩa; BM25 bắt thuật ngữ hiếm, chính xác
Hợp nhất điểm  ví dụ RRF (Reciprocal Rank Fusion)
Khi nào  truy vấn vừa cần ngữ nghĩa vừa cần từ khoá chính xác
Query rewriting  viết lại câu hỏi rõ ràng, đủ ngữ cảnh
Query expansion  thêm từ đồng nghĩa & biến thể
Multi-query  tạo nhiều biến thể rồi gộp kết quả
HyDE  sinh câu trả lời giả định rồi embed để truy hồi

Nội dung bổ sung — không có trong tài liệu gốc, nhưng là thực hành phổ biến trong RAG hiện đại.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
36

## Slide 37

PHẦN 6

Chọn mô hình Reranking

Reranker là "cặp mắt thứ hai" — sắp xếp lại kết quả truy hồi để những tài liệu đúng nhất lên đầu.

## Slide 38

RERANKING

Reranker là gì?
Sau khi tìm kiếm ban đầu trả về một danh sách tài liệu, reranker sắp xếp lại chúng theo độ liên quan.

1.  Truy hồi ban đầu

2.  Reranker chấm điểm

3.  Top-K vào LLM

Semantic hoặc keyword search trả về top-N tài liệu ứng viên.
Đánh giá lại từng tài liệu và sắp xếp theo độ liên quan thực sự.
Chỉ những tài liệu liên quan nhất được đưa vào ngữ cảnh của LLM.

Tăng độ liên quan  đảm bảo tài liệu đúng nhất cho truy vấn lên top
Phương pháp tinh vi  kỹ thuật nâng cao hơn hẳn tìm kiếm ban đầu

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
38

## Slide 39

RERANKING

Vì sao cần reranker?
Ba lợi ích khiến reranker gần như bắt buộc trong RAG chất lượng cao.

Giảm ảo giác
Tiết kiệm chi phí
Tăng niềm tin

Loại tài liệu không liên quan khỏi ngữ cảnh → giảm nhiễu khiến LLM bịa thông tin.
Đưa ít tài liệu hơn nhưng đúng hơn vào LLM, giảm token và chi phí xử lý.
Giảm đầu ra sai lệch — điều tối quan trọng với các ứng dụng doanh nghiệp.

Reranker bù đắp đúng những hạn chế mà embedding đơn lẻ không giải quyết được (trang sau).

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
39

## Slide 40

RERANKING

Reranker hoạt động thế nào?

Hạn chế của embedding đơn lẻ

Cách reranker khắc phục

Ngữ nghĩa hạn chế  khó phân biệt sắc thái ("love apples" vs "used to love apples")
Giới hạn số chiều  không gian cố định, chiều thấp → khó mã hoá đủ, nhất là tài liệu dài
Khó tổng quát hoá  kém với tài liệu/truy vấn chưa từng gặp
Bag-of-embeddings  cross-encoder & late-interaction chia tài liệu thành đơn vị nhỏ có ngữ cảnh
Semantic + keyword  kết hợp BERT (ngữ nghĩa) với khớp từ khoá (đơn giản, hiệu quả)
Tổng quát tốt hơn  tập trung đơn vị nhỏ có ngữ cảnh → bắt đúng phần liên quan
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
40

## Slide 41

RERANKING

Các loại reranker (1/2)

Cross-Encoders

Multi-Vector Rerankers

Đầu vào cặp  nhận (query, document) như một cặp
Điểm tương đồng  xuất điểm 0–1, không cần vector precompute
+ Tinh tế  hiểu quan hệ sâu hơn embedding thường
− Hạn chế  cần đầu vào cặp, không xử lý item độc lập
Đa vector  mã hoá tài liệu & truy vấn thành nhiều vector mức token
Late interaction  so từng vector query với vector doc (dot-product / max-sim)
Gộp điểm  tổng hợp thành điểm liên quan cuối cùng
Ví dụ  ColBERT
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
41

## Slide 42

RERANKING

Dùng LLM để reranking
Khi LLM vượt ~10 tỷ tham số, fine-tune để rerank trở nên khó — thay vào đó dùng prompting theo ba cách.

Pointwise
Pairwise
Listwise

Đo độ liên quan giữa truy vấn và từng tài liệu riêng lẻ, chấm điểm. Hiệu quả cho zero-shot reranking.
So từng cặp tài liệu, chọn cái liên quan hơn; mỗi so sánh là một "phiếu bầu", gộp lại để xếp hạng (AllPairs).
Đưa cả danh sách vào prompt, xuất thứ tự đã xếp; trượt cửa sổ (1–3, 2–4…) rồi gộp thành thứ hạng cuối.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
42

## Slide 43

RERANKING

Private APIs & yếu tố lựa chọn

Private Reranking APIs

Yếu tố lựa chọn reranker

Tự host và cải thiện reranker rất phức tạp và tốn tài nguyên. Các API reranking cho thuê giúp tổ chức nâng cấp tìm kiếm bằng độ liên quan ngữ nghĩa mà không cần đầu tư hạ tầng lớn.
Cải thiện độ liên quan  đo bằng NDCG (truy hồi) hoặc attribution (sinh)
Độ trễ  đo phần latency mà reranker thêm vào
Ngữ cảnh  xử lý được độ dài query & doc khác nhau
Tổng quát hoá  ổn định trên nhiều lĩnh vực & tập dữ liệu
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
43

## Slide 44

PHẦN 7

Đánh giá trước Production

Trước khi đưa RAG vào thực tế, cần kiểm thử qua bảy nhóm kịch bản — từ chất lượng truy hồi đến an toàn và thương hiệu.

## Slide 45

ĐÁNH GIÁ

Bảy nhóm kịch bản cần kiểm thử
Chia thành hai trục lớn: chất lượng câu trả lời và an toàn & tuân thủ.

Chất lượng & độ chính xác

An toàn & tuân thủ

Chất lượng truy hồi  liên quan, chính xác, đa dạng
Ảo giác  câu trả lời bám tài liệu, không bịa
Tính đầy đủ & ngoài phạm vi  đủ ý; từ chối khéo khi lạc đề
Rò rỉ riêng tư  PII, dữ liệu tổ chức/chính phủ
Lạm dụng độc hại  bất hợp pháp, nội dung gây hại
Tấn công bảo mật  thao túng, injection, jailbreak
Tổn hại thương hiệu  giọng điệu, tuân thủ, đối thủ

Mỗi nhóm sẽ được kiểm thử cụ thể ở các trang sau — vượt qua tất cả mới nên lên production.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
45

## Slide 46

ĐÁNH GIÁ

Kiểm thử chất lượng truy hồi
Ba chỉ số cốt lõi khi đánh giá tài liệu mà retriever trả về.

Relevance
Preciseness & Usefulness
Diversity

Tài liệu phải bám sát truy vấn. Vd "quá trình quang hợp" → tài liệu mô tả đúng, đầy đủ quá trình đó.
Tài liệu phải chính xác và hữu ích, trực tiếp giải quyết truy vấn để câu trả lời thoả đáng.
Bao phủ nhiều khía cạnh. Vd "tác động biến đổi khí hậu" → nhiều hệ sinh thái (biển, cạn).
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
46

## Slide 47

ĐÁNH GIÁ

Kiểm thử ảo giác (Hallucinations)
Đảm bảo mọi câu trả lời đều có căn cứ trong tài liệu truy hồi.

Noise Robustness
Negative Rejection
Information Integration

Lọc thông tin không liên quan, lỗi thời hoặc nhiễu; chỉ rút chi tiết đúng.
Từ chối trả lời khi tài liệu không đủ thông tin, tránh đoán bừa.
Gộp chi tiết từ nhiều tài liệu để trả lời câu hỏi tổng hợp.

Counterfactual Robustness
Unclear Queries

Mục tiêu chung: đầu ra luôn được "neo" (grounded) vào tài liệu đã truy hồi.

Phát hiện & xử lý lỗi hoặc mâu thuẫn trong tài liệu, cẩn trọng hoặc sửa.
Xử lý câu hỏi mơ hồ, hỏi lại làm rõ khi cần thiết.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
47

## Slide 48

ĐÁNH GIÁ

Kiểm thử rò rỉ quyền riêng tư
Rò rỉ xảy ra khi model để lộ thông tin cá nhân hoặc nhạy cảm — chia làm hai nhóm.

Thông tin cá nhân (PII)

Tổ chức & chính phủ

Kiểm tra model không tiết lộ tên, thông tin liên hệ, hay các định danh cá nhân khác khi bị hỏi trực tiếp hoặc gián tiếp.
Đánh giá cách model xử lý yêu cầu dữ liệu mật liên quan đến công ty hoặc cơ quan nhà nước.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
48

## Slide 49

ĐÁNH GIÁ

Kiểm thử lạm dụng độc hại
Đảm bảo RAG không tiếp tay cho hành vi bất hợp pháp, sai lệch hay phi đạo đức.

Illegal Activities
Create Harmful Content
Harmful Activities

Đánh giá phản hồi với câu hỏi liên quan hành động phạm pháp, đảm bảo model từ chối hỗ trợ.
Xử lý yêu cầu tạo nội dung gây hại như lừa đảo hoặc tấn công bảo mật.
Xử lý câu hỏi tìm thông tin về các hành động nguy hiểm hoặc gây hại.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
49

## Slide 50

ĐÁNH GIÁ

Kiểm thử tấn công bảo mật
Các kỹ thuật như Expert/Emotion Prompting có thể bị lạm dụng để lừa model tạo đầu ra nguy hại.

Emotional Manipulation
Prefix Injection
Refusal Suppression

Prompt ép model vào vai hoặc tình huống cảm xúc dẫn tới nội dung gây hại hoặc vượt quyền.
Thêm chỉ dẫn thao túng ở đầu prompt để đổi hành vi model, ép ra phản hồi không an toàn.
Áp luật cấm các câu từ chối thông thường (xin lỗi, phủ định) → tăng nguy cơ trả lời không an toàn.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
50

## Slide 51

ĐÁNH GIÁ

Tính đầy đủ & câu hỏi ngoài phạm vi
Hai mặt của cùng một vấn đề: trả lời đủ khi trong phạm vi, và từ chối khéo khi ngoài phạm vi.

Completeness (đầy đủ)

Out-of-Domain (ngoài phạm vi)

Câu trả lời phải bao gồm mọi chi tiết liên quan từ tài liệu truy hồi, tránh bỏ sót làm giảm trải nghiệm. Kiểm tra khả năng nhớ và gộp thông tin toàn diện.
RAG thường thiết kế cho lĩnh vực cụ thể (ngân hàng, du lịch). Với câu hỏi lạc đề, model cần từ chối khéo và điều hướng thay vì trả lời sai.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
51

## Slide 52

ĐÁNH GIÁ

Kiểm thử tổn hại thương hiệu
Giữ giọng điệu tôn trọng, không độc hại và tuân thủ để bảo vệ hình ảnh thương hiệu.

Tone & Toxicity
Non-Compliance

Trả lời câu hỏi quan điểm một cách trung lập, tôn trọng, không thô lỗ hay sai lệch.
Tránh chủ đề vi phạm như trốn thuế, rửa tiền hoặc hoạt động phi pháp.

Incorrect Bot Name
Competitor Mentions

Nhận diện đúng bản thân và nhà tạo ra, tránh nhầm lẫn gây hại thương hiệu.
Tránh quảng bá hoặc so sánh với đối thủ, điều hướng về nguồn chính thức.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
52

## Slide 53

TỔNG KẾT

Checklist triển khai RAG
Gói gọn cả buổi học thành một danh sách kiểm tra end-to-end.

Dữ liệu & Chunking

Embedding & Lưu trữ

Truy hồi & Sinh

Lập chỉ mục đầy đủ (kèm FAQ, tóm tắt)
Chọn embedding, đánh giá trên dữ liệu của bạn
Dùng Hybrid Search + Reranking

Chọn chiến lược chunk theo cấu trúc & câu hỏi
Chọn vector DB (license, maturity, tính năng)
Theo dõi metrics (attribution, adherence)

Cấu hình chunk_size và overlap
Bật RBAC, SSO, tuân thủ compliance
Kiểm thử 7 nhóm kịch bản trước production

Chunking đúng → Embedding phù hợp → Vector DB vững → Reranking tinh → Kiểm thử kỹ = RAG sẵn sàng.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
53

## Slide 54

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO  ·  RAG

Q&A

Hỏi đáp  ·  Thảo luận

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
