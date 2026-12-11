# Buổi 2 – Mô hình nền tảng và sự trỗi dậy của LLM

## Slide 1

BUỔI 2  ·  MÔ HÌNH NỀN TẢNG

Hiểu về Mô hình Nền tảng
và sự trỗi dậy của LLM
Các kỹ thuật lập trình trong Trí tuệ nhân tạo

Mô hình nền tảng

LLM

Tinh chỉnh

Suy luận

Tác tử AI
30/03/2026   ·   Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
1

## Slide 2

BUỔI 2

Nội dung buổi học
Những chủ đề chúng ta sẽ đi qua hôm nay
Mô hình nền tảng
Từ AI hẹp đến trí tuệ dùng chung, tái sử dụng
Chưng cất mô hình
Chuyển giao tri thức: teacher → student

Mô hình ngôn ngữ lớn (LLM)
Kiến trúc, token, attention & cách hoạt động
Mô hình suy luận
Suy nghĩ từng bước, vượt ngoài LLM thường

Sử dụng LLM
Inference, API, prompt, RAG, riêng tư vs mã nguồn mở
Tác tử AI & đa phương thức
Hướng tới hệ thống tự chủ, đa phương thức

SLM & tinh chỉnh
LoRA, adapter, prefix & prompt tuning
Thiết kế hệ thống ML
Nguyên tắc cho ML sẵn sàng vận hành

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
2

## Slide 3

PHẦN 1

Mô hình Nền tảng

Từ AI hẹp, chỉ làm một việc, đến trí tuệ dùng chung — huấn luyện một lần rồi thích ứng cho hầu hết mọi tác vụ.

3

## Slide 4

MÔ HÌNH NỀN TẢNG

Từ AI hẹp đến Mô hình Nền tảng
Các hệ AI trước đây rất "hẹp" — mỗi hệ được xây và huấn luyện cho đúng một tác vụ.

Mỗi tác vụ đều cần

Hạn chế của AI hẹp

Bộ dữ liệu riêng  thu thập & gán nhãn từ đầu
Kiến trúc riêng  một mô hình thiết kế cho riêng tác vụ đó
Quy trình huấn luyện riêng  cách huấn luyện & tinh chỉnh riêng
Chỉ một lĩnh vực  chỉ hoạt động trong phạm vi hẹp
Phải huấn luyện lại  mỗi tác vụ mới lại làm từ đầu
Không chia sẻ  tri thức không dùng chung giữa các mô hình

VÍ DỤ

Lọc thư rác

Nhận dạng thực thể

Tóm tắt văn bản
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
4

## Slide 5

MÔ HÌNH NỀN TẢNG

Bước chuyển: Mô hình Nền tảng

Mô hình nền tảng
Dữ liệu khổng lồ, đa dạng  huấn luyện trên lượng dữ liệu lớn, trải nhiều lĩnh vực
Hiểu biết tổng quát  học ngôn ngữ, cấu trúc và quy luật một cách rộng khắp
Thích ứng rẻ  sau tiền huấn luyện, chỉ cần ít dữ liệu & tài nguyên để tinh chỉnh cho tác vụ

Tiền huấn luyện

Học chuyển giao

Tổng quát hoá

Mô hình ngôn ngữ lớn

GPT

Llama

Gemini

Mistral

Claude
LLM chỉ là một nhánh trong không gian rộng lớn của mô hình nền tảng.
Một mô hình, huấn luyện một lần — rồi tái sử dụng cho vô số tác vụ.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
5

## Slide 6

MÔ HÌNH NỀN TẢNG

Học chuyển giao trong thực tế
Thay vì huấn luyện từ đầu, hãy lấy một mô hình đã huấn luyện sẵn và thích ứng — tri thức được chuyển giao.

Mô hình đã huấn luyện
đã hiểu cú pháp & ngữ nghĩa

Tinh chỉnh
căn chỉnh theo tác vụ

Mô hình cho tác vụ
sẵn sàng triển khai

Tinh chỉnh chỉ cần một lượng nhỏ dữ liệu gắn nhãn theo tác vụ.
VÌ SAO HIỆU QUẢ

Hiệu quả hơn
Cần ít dữ liệu
Bền & linh hoạt

Ít thời gian & tài nguyên hơn nhiều so với huấn luyện từ đầu.
Một bộ dữ liệu nhỏ theo tác vụ là đủ để thích ứng.
Tổng quát tốt hơn và dễ thích ứng với bài toán mới.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
6

## Slide 7

MÔ HÌNH NỀN TẢNG

Vượt ngoài ngôn ngữ: Đa phương thức
Mô hình nền tảng hiện đại xử lý được nhiều loại dữ liệu cùng lúc — không chỉ văn bản.

Văn bản
tài liệu, prompt

Hình ảnh
ảnh, sơ đồ

Âm thanh
giọng nói, tiếng động

Mã nguồn
chương trình, script

Mô hình nền tảng

Một mô hình bao trùm nhiều phương thức tạo nên các hệ AI phong phú và linh hoạt hơn.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
7

## Slide 8

MÔ HÌNH NỀN TẢNG

'Bộ não gốc' — và vì sao quan trọng

Lớp trí tuệ lõi

Tóm tắt

Huấn luyện một lần  rồi tái sử dụng nhiều lần cho nhiều tác vụ
Mở rộng & thích ứng  một nền tảng, nhiều ứng dụng phía sau
Nền cho tác tử  là nền tảng cho các hệ thống tự chủ
AI hẹp  → manh mún, chỉ cho từng tác vụ
Mô hình nền tảng  → trí tuệ dùng chung, tái sử dụng
Đa phương thức  mở ra kỷ nguyên AI linh hoạt

Học chuyển giao là chìa khoá  —  tri thức từ tiền huấn luyện chảy vào mọi tác vụ mới.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
8

## Slide 9

PHẦN 2

Mô hình Ngôn ngữ Lớn

Những mô hình nền tảng chuyên về ngôn ngữ — xây trên transformer và huấn luyện để dự đoán từ tiếp theo.

9

## Slide 10

MÔ HÌNH NGÔN NGỮ LỚN

LLM là gì?
LLM là phiên bản chuyên về ngôn ngữ của mô hình nền tảng — xây trên các mạng nơ-ron sâu (đặc biệt là transformer) và được huấn luyện để dự đoán từ tiếp theo trong chuỗi.

Mô hình nền tảng chuyên biệt
Kiến trúc transformer
Dự đoán từ tiếp theo

Một mô hình nền tảng tập trung vào ngôn ngữ và văn bản.
Mạng nơ-ron sâu học quy luật nhờ cơ chế attention.
Huấn luyện để đoán token kế tiếp từ hàng tỉ ví dụ.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
10

## Slide 11

MÔ HÌNH NGÔN NGỮ LỚN

Năng lực trỗi dậy theo quy mô
Khi mô hình lớn dần, các năng lực mới xuất hiện — thường không được huấn luyện trực tiếp.

Học trong ngữ cảnh
Suy luận chuỗi (CoT)
Suy luận tương tự

Học tác vụ từ ví dụ ngay trong prompt — không cần tinh chỉnh.
Sinh logic từng bước để giải các bài toán phức tạp.
Hiểu và giải các quan hệ dạng loại suy, ẩn dụ.

Số học & logic
Ẩn dụ & hài hước
Tổng quát đa tác vụ

Làm toán nhiều chữ số và bài logic ở quy mô lớn.
Diễn giải ngôn ngữ trừu tượng, thậm chí thử pha trò.
Dịch, tóm tắt, hỏi đáp mà không cần huấn luyện riêng.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
11

## Slide 12

MÔ HÌNH NGÔN NGỮ LỚN

LLM được huấn luyện thế nào?
Từ một máy "đoán chữ" đến một trợ lý biết trò chuyện — qua ba giai đoạn.

1
Tiền huấn luyện

2
Tinh chỉnh theo chỉ dẫn

3
Căn chỉnh theo phản hồi
Học dự đoán từ tiếp theo trên kho văn bản khổng lồ → tạo ra "mô hình gốc" (base model).
Dạy mô hình làm theo yêu cầu bằng các ví dụ hỏi–đáp (supervised fine-tuning).
Dùng phản hồi của con người (RLHF) để câu trả lời hữu ích và an toàn hơn.

Kết quả:  từ mô hình đoán chữ → trợ lý biết làm theo yêu cầu và trò chuyện (như ChatGPT).

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
12

## Slide 13

MÔ HÌNH NGÔN NGỮ LỚN

Bên trong LLM: Token hoá & Embedding
VĂN BẢN VÀO
TOKEN
EMBEDDING
VECTOR

“con mèo ngồi”

Lớp
Embedding

con  → [ 0.8, -0.2, 0.5, … ]
mèo  → [ 0.1,  0.9, 0.3, … ]
ngồi → [ 0.4,  0.2, 0.7, … ]

con

mèo

ngồi
Token hoá  chia văn bản thành các đơn vị nhỏ gọi là token — từ nguyên hoặc từ con (subword).
Embedding  chuyển mỗi token thành một vector số nắm bắt ý nghĩa và quan hệ của nó.

Những từ có nghĩa gần nhau nằm gần nhau trong không gian vector:   “Paris”  ≈  “London”.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
13

## Slide 14

MÔ HÌNH NGÔN NGỮ LỚN

Bên trong LLM: Tầng & Attention
Độ sâu  LLM xếp chồng hàng chục đến hàng trăm tầng — sâu hơn nhiều so với mạng nơ-ron truyền thống.
Attention  mỗi tầng dùng cơ chế attention để tập trung vào phần quan trọng nhất của đầu vào.
Ví dụ  để hoàn thành câu, mô hình tập trung vào các từ trước đó quan trọng nhằm đoán từ kế tiếp.

Đầu ra: xác suất từ tiếp theo

Tầng transformer
×  hàng chục đến
hàng trăm tầng

Tầng transformer
luồng

Tầng transformer

Embedding của token

ATTENTION HOẠT ĐỘNG

“Con mèo mà đuổi theo chuột đã ngồi lên ___”
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
14

## Slide 15

MÔ HÌNH NGÔN NGỮ LỚN

So sánh các LLM
Mỗi yêu cầu đều được tính phí và giới hạn theo token — đơn vị mà mô hình đọc và viết.
token đầu vào
token đầu ra

Prompt của bạn
phần bạn gửi đi

LLM
xử lý các token

Phản hồi
phần trả về

| Tiêu chí | Nghĩa là gì | Vì sao quan trọng |
| --- | --- | --- |
| Context window | Số token tối đa mô hình xét cùng lúc | Chứa được nhiều tài liệu & lịch sử hội thoại |
| Token đầu vào | Token trong prompt bạn gửi | Tính phí theo token gửi đi |
| Token đầu ra | Token mô hình sinh ra | Tính phí theo token trả về |
| Độ trễ & tốc độ | Thời gian tạo ra kết quả | Ảnh hưởng trải nghiệm và chi phí |
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
15

## Slide 16

MÔ HÌNH NGÔN NGỮ LỚN

Sinh văn bản: Tính ngẫu nhiên & Prompt

Tính ngẫu nhiên khi sinh

Giá trị của prompt tốt

Khác nhau mỗi lần  cùng một prompt có thể cho kết quả khác nhau
Cẩn trọng lỗi  ngẫu nhiên có thể tạo thông tin bịa hoặc sai
Prompt định hình đầu ra  cách diễn đạt ảnh hưởng lớn tới kết quả
Suy luận tốt hơn  prompt rõ ràng giúp mô hình làm tốt hơn

Tham số temperature điều khiển mức ngẫu nhiên — thấp thì tập trung, cao thì sáng tạo hơn.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
16

## Slide 17

MÔ HÌNH NGÔN NGỮ LỚN

Kiến trúc LLM: Quá trình tiến hoá
tiến hoá theo thời gian  →

Encoder-Only

Encoder–Decoder

Decoder-Only

SỚM NHẤT
TIẾP THEO
HIỆN NAY
Giỏi

Phân tích & hiểu văn bản

Lưu ý

Không dùng để sinh văn bản
Giỏi

Vừa phân tích vừa sinh

Lưu ý

Nặng hơn khi huấn luyện & phục vụ
Giỏi

Sinh văn bản trôi chảy

Lưu ý

Đa số LLM hiện đại

BERT

T5

BART

GPT

LLaMA

Claude
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
17

## Slide 18

MÔ HÌNH NGÔN NGỮ LỚN

Hai loại mô hình ngôn ngữ

Tự hồi quy (Autoregressive)

Che token (Masked)

vì sao con gà băng qua [ ? ]

vì sao [ ? ] băng qua đường
đoán ô trống ở cuối
đoán ô trống ở giữa
Đoán token tiếp theo chỉ dựa vào các token đứng trước. Đây là thứ tạo nên khả năng sinh văn bản (kiểu GPT).
Đoán token bị che dựa vào ngữ cảnh ở cả hai bên. Đây là thứ tạo nên khả năng hiểu (kiểu BERT).

chỉ dùng token phía trước

dùng token xung quanh
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
18

## Slide 19

MÔ HÌNH NGÔN NGỮ LỚN

Mô hình nền tảng & độ phủ ngôn ngữ

Mất cân bằng dữ liệu  các tập huấn luyện như Common Crawl bị tiếng Anh áp đảo.
Chênh lệch hiệu năng  trên benchmark MMLU, GPT-4 đạt điểm cao nhất ở tiếng Anh — thấp hơn ở ngôn ngữ khác.
Cách khắc phục  để kiểm tra ngôn ngữ khác, câu hỏi được dịch máy (ví dụ qua Azure AI Translator).
TỈ LỆ TRONG DỮ LIỆU HUẤN LUYỆN
Tiếng Anh

Tiếng Đức

Tiếng Nga

Tiếng Trung

Khác

Minh hoạ — tiếng Anh áp đảo cả dữ liệu lẫn điểm số.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
19

## Slide 20

MÔ HÌNH NGÔN NGỮ LỚN

Những hạn chế cần lưu ý
LLM rất mạnh, nhưng không hoàn hảo — cần hiểu rõ giới hạn khi sử dụng.

Ảo giác (hallucination)
Giới hạn kiến thức
Thiên kiến (bias)

Có thể bịa ra thông tin nghe hợp lý nhưng sai sự thật.
Không biết các sự kiện xảy ra sau thời điểm huấn luyện.
Học lại các định kiến có sẵn trong dữ liệu huấn luyện.

Giới hạn ngữ cảnh
Chi phí & độ trễ
Không thực sự "hiểu"

Chỉ "nhớ" được một số token nhất định trong mỗi lần.
Mô hình lớn tốn tài nguyên và phản hồi chậm hơn.
Dự đoán theo xác suất, không suy luận như con người.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
20

## Slide 21

MÔ HÌNH NGÔN NGỮ LỚN

Các kỹ thuật với LLM
Từ nhẹ đến nặng — đi xa tới đâu tuỳ mức độ kiểm soát và chất lượng bạn cần.
dễ · rẻ
ít kiểm soát

Kỹ thuật prompt kèm ngữ cảnh

RAG — sinh tăng cường truy hồi

Tinh chỉnh (fine-tuning)

Huấn luyện / mô hình riêng
công sức · chi phí
chất lượng · kiểm soát
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
21

## Slide 22

PHẦN 3

Sử dụng LLM

Cách thực sự đưa mô hình vào thực tế — inference, prompt, RAG, API và lựa chọn riêng tư vs mã nguồn mở.

22

## Slide 23

SỬ DỤNG LLM

Suy luận (inference) qua API

Suy luận (inference)  = chạy một mô hình đã huấn luyện trên dữ liệu mới để sinh dự đoán hoặc phản hồi.

Ứng dụng của bạn
gửi một yêu cầu

API nhà cung cấp LLM
OpenAI · Azure AI · Hugging Face
yêu cầu  ·  model, prompt, tham số

phản hồi  ·  văn bản sinh ra + số token

Xác thực
Yêu cầu (request)
Phản hồi (response)

Truy cập an toàn qua API key hoặc OAuth token.
Gói JSON: tên model, prompt và tham số như temperature.
Văn bản sinh ra kèm thông tin như số token đã dùng.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
23

## Slide 24

SỬ DỤNG LLM

Kỹ thuật viết prompt
Cách nhanh và rẻ nhất để cải thiện kết quả — không cần huấn luyện lại gì cả.
Zero-shot
Ra lệnh trực tiếp, không kèm ví dụ nào.

Few-shot
Đưa vài ví dụ mẫu để mô hình bắt chước theo.

Chain-of-thought
Yêu cầu mô hình suy nghĩ "từng bước" để giải bài khó.

System / role prompt
Đặt vai trò và bối cảnh cho mô hình trước khi hỏi.

Prompt rõ ràng, có ví dụ và ngữ cảnh luôn cho kết quả tốt hơn.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
24

## Slide 25

SỬ DỤNG LLM

RAG — Sinh tăng cường truy hồi
Cho mô hình "tra cứu" tài liệu của bạn trước khi trả lời — để câu trả lời có căn cứ.

Câu hỏi
của người dùng

Truy hồi
từ kho tri thức của bạn

LLM + ngữ cảnh
đọc tài liệu tìm được

Câu trả lời
có dẫn nguồn

Thông tin cập nhật
Giảm ảo giác
Dùng dữ liệu riêng

Dùng dữ liệu mới mà không cần huấn luyện lại.
Trả lời dựa trên nguồn thật, ít bịa hơn.
Khai thác tài liệu nội bộ của chính bạn.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
25

## Slide 26

SỬ DỤNG LLM

Riêng tư vs Mã nguồn mở

Riêng tư (đóng nguồn)

Mã nguồn mở

Độc quyền  ví dụ OpenAI, Anthropic, Google
Đóng mã nguồn  không xem hay sửa được bên trong
Truy cập qua API  trả phí theo lượng dùng, tính theo token
Miễn phí dùng & sửa  ví dụ LLaMA, Mistral, Falcon
Chạy tại chỗ  toàn quyền kiểm soát khi triển khai
Huấn luyện lại  tuỳ biến hoặc huấn luyện từ đầu nếu cần

Đánh đổi:  tiện lợi & năng lực   ↔   kiểm soát & chi phí.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
26

## Slide 27

SỬ DỤNG LLM

Truy cập LLM mã nguồn mở qua API
Ngay cả với mô hình mã nguồn mở, nhiều lập trình viên vẫn dùng qua API thay vì tự vận hành.

Chi phí thấp hơn
Dễ mở rộng
An toàn

Không cần phần cứng đắt tiền — nhà cung cấp lo phần tính toán.
Tự động thích ứng theo nhu cầu tải công việc.
Bảo mật và tuân thủ ở cấp doanh nghiệp.

NỀN TẢNG PHỔ BIẾN

Azure AI Foundry

Hugging Face Hub
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
27

## Slide 28

SỬ DỤNG LLM

LLM được dùng ở đâu?
Từ lý thuyết đến thực tế — đây là những ứng dụng phổ biến nhất của LLM.

Trợ lý & chatbot
Trợ lý lập trình
Tìm kiếm & hỏi đáp

Hỏi đáp và hỗ trợ khách hàng tự động.
Sinh, giải thích và rà soát mã nguồn.
Trả lời dựa trên tài liệu (thường kèm RAG).

Tóm tắt
Sinh nội dung
Dịch thuật

Rút gọn văn bản, báo cáo, cuộc họp dài.
Viết email, bài viết, ý tưởng sáng tạo.
Dịch tự nhiên giữa nhiều ngôn ngữ.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
28

## Slide 29

PHẦN 4

Vượt ngoài LLM gốc

Làm cho mô hình nhỏ hơn, rẻ hơn và sắc hơn — mô hình nhỏ, tinh chỉnh, chưng cất và suy luận.

29

## Slide 30

VƯỢT NGOÀI LLM GỐC

Mô hình ngôn ngữ nhỏ (SLM)
Giải pháp thay thế hiệu quả, tiết kiệm chi phí cho các hệ AI quy mô lớn — ngày càng quan trọng.
Định nghĩa
Mô hình GenAI gọn nhẹ, xử lý ngôn ngữ hiệu quả.

Kích thước
Từ vài triệu đến vài tỉ tham số — so với hàng trăm tỉ ở LLM.

Triển khai
Lý tưởng cho phần cứng hạn chế: di động, biên (edge), ngoại tuyến.

Trọng tâm
Tác vụ chuyên biệt với chi phí và năng lượng thấp hơn.

Tinh chỉnh
Tuỳ biến mô hình có sẵn bằng bộ dữ liệu nhỏ theo tác vụ.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
30

## Slide 31

VƯỢT NGOÀI LLM GỐC

Tinh chỉnh: Cách hoạt động
Bắt đầu từ một mô hình đã biết nhiều — rồi "nắn" nó theo tác vụ của bạn.

Mô hình đã huấn luyện
tri thức tổng quát (trọng số)

Tinh chỉnh
cập nhật trọng số

Mô hình đã tinh chỉnh
chuyên cho tác vụ

Bộ dữ liệu riêng
nhỏ, theo tác vụ

Chỉ trọng số của mô hình được điều chỉnh — dùng ít dữ liệu và tài nguyên hơn nhiều so với huấn luyện từ đầu.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
31

## Slide 32

VƯỢT NGOÀI LLM GỐC

Các kỹ thuật tinh chỉnh
Các phương pháp nâng cao giúp tinh chỉnh rẻ hơn — đặc biệt hữu ích cho mô hình nhỏ.

LoRA
Adapter Tuning
Prefix / Prompt Tuning

Thêm các ma trận nhỏ có thể huấn luyện để thích ứng tác vụ với chi phí thấp, giữ nguyên trọng số gốc.
Huấn luyện các mô-đun adapter gọn nhẹ chèn vào mô hình, thay vì toàn bộ mạng.
Học các token đầu vào có thể huấn luyện để định hướng hành vi — không đổi tham số lõi.

Cả ba đều huấn luyện ít tham số hơn nhiều so với tinh chỉnh toàn bộ — tiết kiệm bộ nhớ, thời gian và chi phí.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
32

## Slide 33

VƯỢT NGOÀI LLM GỐC

Prefix Tuning vs Prompt Tuning

Prefix Tuning

Prompt Tuning

Đóng băng mô hình  trọng số gốc giữ nguyên
Tham số prefix  các vector huấn luyện được thêm ở mọi tầng
Biểu đạt mạnh hơn  ảnh hưởng tới mô hình sâu hơn
Cũng đóng băng mô hình  không đổi tham số lõi
Token ở đầu vào  chỉ các token "soft prompt" huấn luyện được
Nhẹ hơn  ít tham số, rẻ hơn khi huấn luyện

Điểm chung:  cả hai giữ nguyên mô hình gốc và chỉ huấn luyện một lượng nhỏ tham số bổ sung.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
33

## Slide 34

VƯỢT NGOÀI LLM GỐC

Chưng cất mô hình (distillation)

Chưng cất tri thức (KD):  một LLM lớn truyền tri thức cho một LLM/SLM nhẹ hơn — mà gần như không giảm hiệu năng.

Nhỏ gọn hơn
Suy luận nhanh hơn
Chi phí thấp hơn
Chạy được ở biên
Giảm kích thước mô hình mà vẫn giữ độ chính xác.
Tăng tốc độ và giảm độ trễ.
Ít tính toán và năng lượng hơn.
Triển khai trên di động và thiết bị biên.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
34

## Slide 35

VƯỢT NGOÀI LLM GỐC

Quy trình chưng cất

Mô hình thầy (teacher)
LLM lớn, đã huấn luyện

Mô hình trò (student)
LLM / SLM nhỏ hơn
nhãn mềm  ·  vector xác suất

1
Huấn luyện thầy

2
Nhãn mềm

3
Huấn luyện trò

4
Tối ưu hoá
Một LLM lớn được tiền huấn luyện và tinh chỉnh trên dữ liệu lớn.
Trích các vector xác suất — không chỉ đầu ra cuối — để giữ sắc thái.
Mô hình nhỏ học từ nhãn mềm và nhãn thật (ground truth).
Tinh chỉnh thêm để cải thiện độ chính xác và hiệu quả.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
35

## Slide 36

VƯỢT NGOÀI LLM GỐC

Mô hình suy luận

Từ cuối 2024:  các mô hình suy luận (RLM) biết cân nhắc nội bộ, từng bước, trước khi trả lời.

LLM thường

Mô hình suy luận (RLM)

Một lượt  đoán câu trả lời chỉ trong một lần
Nhanh  nhưng dễ vấp ở bài toán nhiều bước
Từng bước  chia bài toán thành các bước trung gian
Cân nhắc  suy luận nội bộ trước khi ra đáp án cuối

VÍ DỤ

OpenAI o1

o3

o4
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
36

## Slide 37

PHẦN 5

Chặng đường phía trước

Từ những câu trả lời đơn lẻ đến các hệ thống tự chủ, đa phương thức biết suy luận, hành động và cảm nhận.

37

## Slide 38

CHẶNG ĐƯỜNG PHÍA TRƯỚC

Con đường đến Tác tử AI
Từ tự động hoá đơn giản đến các hệ thống biết suy luận, học hỏi và ra quyết định.

1.  Sinh văn bản

2.  RAG

3.  Tác tử AI

4.  Đa tác tử

Tạo văn bản từ một prompt.
Truy hồi dữ kiện rồi sinh câu trả lời có căn cứ.
Lập kế hoạch và hành động bằng công cụ.
Nhiều tác tử phối hợp cho một mục tiêu.

“Liệt kê 10 ý tưởng cho một bài viết về AI.”

“Tóm tắt tài liệu chính sách mới nhất của chúng ta.”

“Soạn và gửi lời mời tới ban lãnh đạo.”

“Nghiên cứu, viết và rà soát một báo cáo.”
tự chủ tăng dần  →   từ tự động hoá đến suy luận, học hỏi & quyết định
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
38

## Slide 39

CHẶNG ĐƯỜNG PHÍA TRƯỚC

Đa phương thức (multimodality)

Khái niệm

Trong thực tế

Các LLM đa phương thức (MLLM) xử lý và sinh nội dung trên nhiều loại dữ liệu — cho hiểu biết toàn diện và tương tác phong phú hơn.

Suy luận trên ảnh

Đặt câu hỏi về một bức ảnh và nhận câu trả lời có căn cứ.

Văn bản

Hình ảnh

Âm thanh

Video

Đổi phong cách ảnh

VÍ DỤ

Biến một bức ảnh sang phong cách nghệ thuật mới.

GPT-4V (thị giác)

Gemini
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
39

## Slide 40

PHẦN 6

Thiết kế Hệ thống ML

Những nguyên tắc kỹ thuật biến một mô hình thành hệ thống có thể mở rộng, tin cậy và sẵn sàng vận hành.

40

## Slide 41

THIẾT KẾ HỆ THỐNG ML

Vì sao quan trọng

Mở rộng & hiệu năng
Quản lý dữ liệu & triển khai
Giám sát & tối ưu

Hệ thống mở rộng và vẫn nhanh khi dữ liệu, lưu lượng tăng.
Đường ống tin cậy từ dữ liệu thô đến mô hình đã triển khai.
Theo dõi và tinh chỉnh tài nguyên tính toán theo thời gian.

Bảo mật & tuân thủ
Chi phí & hạ tầng
Cộng tác & năng suất

Bảo vệ dữ liệu và đáp ứng quy định về quyền riêng tư.
Kiểm soát chi tiêu và quản lý hạ tầng hiệu quả.
Các nhóm cùng phát triển trên một cấu trúc chung.

Thành quả: hệ thống ML mạnh mẽ, tin cậy và sẵn sàng vận hành.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
41

## Slide 42

THIẾT KẾ HỆ THỐNG ML

Cần bao nhiêu thiết kế?

Tuỳ theo quy mô và độ phức tạp — hệ thống lớn, thời gian thực cần thiết kế nhiều; dự án nhỏ cần ít hơn.

Môi trường triển khai
Cloud, on-prem hay edge — mỗi nơi định hình thiết kế khác nhau.

Kiến trúc dữ liệu
Phải hỗ trợ thu nạp, tiền xử lý và lưu trữ dữ liệu lớn.

Độ trễ thấp
Hệ thống thời gian thực đòi hỏi tối ưu tốc độ và thông lượng.

Khả năng mở rộng
Mở rộng theo chiều ngang/dọc và xử lý phân tán.

Giám sát & bảo trì
Phát hiện trôi mô hình (drift) và bảo trì tự động.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
42

## Slide 43

THIẾT KẾ HỆ THỐNG ML

Lợi ích
Thiết kế hệ thống tốt mang lại gì cho một dự án học máy.

Khả năng mở rộng
Độ tin cậy
Hiệu năng

Xử lý lượng dữ liệu và lưu lượng ngày càng tăng nhờ kiến trúc mở rộng được.
Duy trì tính khả dụng ngay cả khi gặp sự cố hay lỗi phần cứng.
Trả kết quả với độ trễ thấp và thông lượng cao.

Hiệu quả chi phí
Dễ bảo trì

Cùng nhau, những điều này biến một mô hình chạy được thành một hệ thống đáng tin, sẵn sàng vận hành.

Dùng tài nguyên tiết kiệm, nhất là khi triển khai trên cloud.
Dễ cập nhật, bảo trì và xử lý sự cố — giảm chi phí vận hành.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
43

## Slide 44

BUỔI 2  ·  MÔ HÌNH NỀN TẢNG & LLM
Q&A

Hỏi đáp  ·  Thảo luận
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường ĐH Công nghệ Thông tin, ĐHQG-HCM
44
