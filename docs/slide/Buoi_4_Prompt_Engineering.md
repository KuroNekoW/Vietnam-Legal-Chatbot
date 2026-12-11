# Buổi 4 – Prompt Engineering

## Slide 1

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO

Prompt Engineering
Nghệ thuật viết prompt hiệu quả cho mô hình GenAI

Zero-shot

Few-shot

Chain-of-Thought

Role & Style

Reasoning

Giảng viên: Đặng Văn Thìn   ·   Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

## Slide 2

NỘI DUNG

Chương trình buổi học
Từ thuật ngữ nền tảng đến các kỹ thuật prompt nâng cao — kèm ví dụ minh hoạ cho từng kỹ thuật.
1 · Terminology
3 · Few-shot Prompting

Thuật ngữ & các thành phần của một prompt
Exemplar, các quyết định thiết kế, kỹ thuật chọn ví dụ
2 · Zero-shot Prompting
4 · Thought Generation

Role, Style, Emotion, S2A, Re-reading
Chain-of-Thought và các biến thể suy luận

Xuyên suốt buổi học:  mỗi kỹ thuật đi kèm một ví dụ prompt thật (giữ nguyên tiếng Anh) để bạn áp dụng được ngay.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
2

## Slide 3

PHẦN 1

Terminology — Thuật ngữ

Một bộ từ vựng chuẩn về prompting giúp trao đổi rõ ràng, tái lập nghiên cứu và phát triển công cụ.

## Slide 4

TERMINOLOGY

Các thành phần của một prompt
Cùng một prompt có thể tách thành nhiều thành phần — mỗi thành phần điều khiển một khía cạnh của đầu ra.

Ví dụ một prompt, tách theo thành phần:

VAI TRÒ
(Role)
"You are an expert copywriter."

CHỈ THỊ
(Directive)
"Write a short product description for a coffee mug."

PHONG CÁCH
(Style)
"Use a witty, informal tone."

VÍ DỤ
(Exemplar)
"Input: water bottle  →  'Stay hydrated, stay legendary.'"

ĐỊNH DẠNG
(Output format)
"Return the answer as a single JSON object."
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
4

## Slide 5

TERMINOLOGY

Các thuật ngữ cốt lõi

Prompting
Prompt Chain
Prompting Technique

Quá trình đưa một prompt cho GenAI, sau đó mô hình sinh ra phản hồi.
Hai hay nhiều prompt template nối tiếp — đầu ra của prompt trước tham số hoá prompt sau.
Một "bản thiết kế" mô tả cách cấu trúc một hoặc nhiều prompt, hay trình tự động của chúng.

Exemplar
Prompt Engineering
PE Technique

Ví dụ về một tác vụ đã hoàn thành, được đưa vào prompt để mô hình học theo.
Quá trình lặp để phát triển prompt bằng cách thay đổi kỹ thuật prompting đang dùng.
Một chiến lược để lặp và cải thiện prompt (ví dụ: thêm ví dụ, đổi cách diễn đạt).
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
5

## Slide 6

TERMINOLOGY

Prompt Engineering là một vòng lặp
Prompt Engineering không phải viết một lần là xong — mà là tinh chỉnh liên tục cho đến khi đạt kết quả mong muốn.

1

2

3

4
Viết prompt
Chạy thử
Đánh giá
Tinh chỉnh

Chọn kỹ thuật & soạn prompt ban đầu.
Đưa prompt vào mô hình, thu kết quả.
So kết quả với mong đợi, tìm điểm yếu.
Sửa prompt hoặc đổi kỹ thuật, rồi lặp lại.

Lặp lại bước 1 → 4 cho đến khi prompt cho kết quả ổn định và đúng mong muốn.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
6

## Slide 7

PHẦN 2

Zero-shot Prompting

Kỹ thuật prompt đơn giản nhất: chỉ mô tả tác vụ, không kèm ví dụ nào. Nền tảng cho mọi kỹ thuật sau.

## Slide 8

ZERO-SHOT

Zero-shot Prompting là gì?
"Zero-shot" nghĩa là "không có ví dụ" — chỉ cung cấp mô tả tác vụ cho mô hình.

Đơn giản nhất  chỉ mô tả tác vụ và phần văn bản để mô hình bắt đầu
Đầu vào linh hoạt  có thể là câu hỏi, đoạn mở đầu, hoặc một chỉ thị
Nền tảng  nhiều kỹ thuật nâng cao (như CoT) được xây trên zero-shot

PROMPT
Classify movie reviews as POSITIVE, NEUTRAL or NEGATIVE.

Review: "Her" is a disturbing masterpiece. I wish there were more movies like this.

Sentiment:

OUTPUT
POSITIVE
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
8

## Slide 9

ZERO-SHOT

Role Prompting — gán vai trò
Gán cho mô hình một vai trò cụ thể để định hình giọng điệu, phong cách và chuyên môn của câu trả lời.

Lợi ích  câu trả lời liên quan và giàu thông tin hơn
Cách làm  mở đầu prompt bằng "You are a/an ..."
Mẹo  vai trò càng cụ thể, đầu ra càng đúng ngữ cảnh

PROMPT
You are a senior travel guide for Japan.
Suggest 3 must-see places in Kyoto for a first-time visitor, with one short reason each.

OUTPUT
Fushimi Inari Shrine — iconic red torii gates.
Kinkaku-ji — the stunning Golden Pavilion.
Arashiyama Bamboo Grove — a magical walk.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
9

## Slide 10

ZERO-SHOT

Style Prompting — chỉ định phong cách
Nêu rõ phong cách, giọng điệu hay thể loại mong muốn ngay trong prompt để định hình đầu ra.
Một số phong cách thường dùng:

PROMPT

Formal

Informal

Humorous

Persuasive

Descriptive
Explain how a neural network learns, in a humorous and informal tone, as if talking to a curious teenager.

Direct

Inspirational

Confrontational
Tương đương  có thể đạt hiệu quả tương tự bằng role prompting

OUTPUT
Okay, picture a toddler learning to catch a ball: it fumbles, guesses, and slowly gets better every throw. A neural network is basically that toddler — just with a lot more math and zero snack breaks...
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
10

## Slide 11

ZERO-SHOT

Style Prompting — thư viện ví dụ
Vài prompt mẫu để bạn thấy sức mạnh của việc chỉ định phong cách (giữ nguyên tiếng Anh).

PROMPT 1

PROMPT 2
Write a passage about love that makes the reader feel [angry / fearful / happy / sad].
Write a formal email to my boss requesting a day off.

PROMPT 3

PROMPT 4
Write a resignation letter that's brutally honest but still polite.
Summarize Romeo and Juliet as if it's a dramatic tabloid article.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
11

## Slide 12

ZERO-SHOT

Emotion Prompting — thêm yếu tố cảm xúc
Chèn các câu mang ý nghĩa tâm lý ("This is important to my career") có thể cải thiện hiệu năng của LLM.

EX 1

PROMPT
Are you sure that's your final answer? Believe in your abilities and strive for excellence. Your hard work will yield remarkable results.
Solve this math problem. This is very important to my career, so please think carefully.

What is 17 × 24?

EX 2

Stay focused and dedicated to your goals. Your consistent efforts will lead to outstanding achievements.

OUTPUT
Let me be careful here.
17 × 24 = 17 × 20 + 17 × 4 = 340 + 68 = 408.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
12

## Slide 13

ZERO-SHOT

System 2 Attention (S2A)
Yêu cầu LLM viết lại prompt, loại bỏ thông tin không liên quan đến câu hỏi — rồi mới trả lời.

1.  Prompt gốc

2.  LLM viết lại

3.  LLM trả lời

Có thể lẫn thông tin gây nhiễu hoặc thiên lệch.
Loại bỏ phần không liên quan, giữ lại câu hỏi cốt lõi.
Dựa trên prompt đã "làm sạch" → câu trả lời chính xác hơn.

S2A đạt hiệu năng gần ngang "Oracle Prompt" dù không được cung cấp thông tin chuẩn — nhờ tự lọc nhiễu trước khi suy luận.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
13

## Slide 14

ZERO-SHOT

Re-reading (RE2) — đọc lại câu hỏi
Thêm câu "Read the question again:" và lặp lại câu hỏi — đơn giản nhưng cải thiện suy luận, nhất là câu hỏi phức tạp.
Rất đơn giản  chỉ thêm một câu và lặp lại câu hỏi
Hiệu quả  cải thiện ổn định trên các benchmark suy luận số học
Vì sao  giúp mô hình "chú ý" kỹ hơn tới đề bài

PROMPT (RE2)
{Your question here}

Read the question again:

{Your question here}

Let's work through this carefully.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
14

## Slide 15

PHẦN 3

Few-shot Prompting

Đưa cho mô hình vài ví dụ mẫu để nó học theo khuôn mẫu — mạnh hơn zero-shot cho các tác vụ có quy luật rõ.

## Slide 16

FEW-SHOT

Few-shot Prompting là gì?
Cung cấp nhiều exemplar (ví dụ mẫu) để mô hình thấy khuôn mẫu cần tuân theo.

Cho xem khuôn mẫu  mô hình bắt chước theo mẫu trong các ví dụ
Nhiều hơn one-shot  càng nhiều ví dụ đúng, khả năng bám mẫu càng cao
Phù hợp  tác vụ phân loại, trích xuất, định dạng có quy luật

PROMPT
Tweet: "I loved the new movie!"  →  Positive
Tweet: "The flight was delayed again..."  →  Negative
Tweet: "The meeting is at 3pm."  →  Neutral
Tweet: "This phone has amazing battery life!"  →

OUTPUT
Positive
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
16

## Slide 17

FEW-SHOT

Chọn exemplar như thế nào?
Chất lượng ví dụ quyết định chất lượng đầu ra — một lỗi nhỏ cũng có thể làm mô hình nhầm lẫn.

Liên quan
Đa dạng & chất lượng

Ví dụ phải sát với tác vụ bạn muốn thực hiện.
Ví dụ phong phú, chất lượng cao, viết chuẩn.

Có edge case
Cẩn thận lỗi nhỏ

Thêm trường hợp bất thường để đầu ra bền vững hơn.
Một ví dụ sai có thể khiến mô hình cho kết quả ngoài ý muốn.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
17

## Slide 18

FEW-SHOT · DESIGN DECISIONS

Số lượng & thứ tự ví dụ

Exemplar Quantity

Ordering & Label Distribution

Nhiều hơn → tốt hơn  nhất là với mô hình lớn
Có thể bão hoà  lợi ích giảm dần sau khoảng 20 ví dụ
Long-context  thêm ví dụ vẫn tiếp tục tăng hiệu năng
Thứ tự ví dụ  ảnh hưởng lớn — độ chính xác có thể dao động từ -50% đến 90%
Phân bố nhãn  lệch nhiều về một lớp → mô hình thiên lệch về lớp đó
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
18

## Slide 19

FEW-SHOT · DESIGN DECISIONS

Chất lượng nhãn · Định dạng · Độ tương đồng

Label Quality
Format
Similarity

Tính đúng của nhãn đôi khi không quá quan trọng (mô hình lớn chịu được nhãn sai) — nhưng trong vài trường hợp lại ảnh hưởng lớn. Cần cân nhắc!
"Q: {input}, A: {label}" là format phổ biến. Nên thử nhiều format; format xuất hiện nhiều trong dữ liệu huấn luyện thường cho kết quả tốt hơn.
Chọn ví dụ giống mẫu test thường có lợi; nhưng đôi khi ví dụ đa dạng lại giúp cải thiện hiệu năng.

FORMAT PHỔ BIẾN
Q: {input}      A: {label}        (thử thêm: "Input / Output", "Question / Answer"…)
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
19

## Slide 20

FEW-SHOT

Kỹ thuật chọn ví dụ tự động
Khi khó chọn ví dụ thủ công, có các phương pháp chọn exemplar tối ưu một cách tự động.

K-Nearest Neighbor (KNN)
Vote-K
Prompt Mining

Chọn các ví dụ giống mẫu test nhất để tăng hiệu năng. Hiệu quả nhưng tốn thời gian & tài nguyên khi sinh prompt.
Giai đoạn 1: mô hình đề xuất ví dụ chưa gán nhãn cho người gán. Giai đoạn 2: dùng pool đã gán, đảm bảo ví dụ mới đủ khác biệt để tăng đa dạng.
Khai thác "middle words" tối ưu qua phân tích corpus lớn. Format xuất hiện nhiều trong corpus thường cho hiệu năng tốt hơn "Q: A:".
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
20

## Slide 21

PHẦN 4

Thought Generation

Nhóm kỹ thuật buộc mô hình trình bày lập luận trong khi giải bài — thường cho câu trả lời chính xác hơn hẳn.

## Slide 22

THOUGHT GENERATION

Tổng quan nhóm kỹ thuật suy luận
Cốt lõi chung: buộc mô hình "nghĩ ra tiếng" — trình bày lập luận trước khi đưa đáp án cuối.

Zero-shot reasoning
Few-shot reasoning
Tự động hoá

Không cần ví dụ — chỉ thêm câu kích hoạt như "Let's think step by step" (Zero-Shot-CoT, Step-back, ThoT…).
Kèm ví dụ có sẵn chuỗi suy luận để mô hình học theo (Few-Shot CoT, Contrastive CoT…).
Sinh hoặc chọn chuỗi suy luận một cách tự động (Auto-CoT, Active, Uncertainty-Routed, Complexity-based).

Suy luận đặc biệt hữu ích cho bài toán số học, logic và câu hỏi phức tạp cần nhiều bước.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
22

## Slide 23

THOUGHT GENERATION

Chain-of-Thought (CoT) Prompting
Khuyến khích mô hình thể hiện quá trình suy nghĩ trước khi đưa đáp án — so sánh trực tiếp bên dưới.
Không có CoT
Có CoT

PROMPT

PROMPT
When I was 3 years old, my partner was 3 times my age. Now I am 20. How old is my partner?
When I was 3 years old, my partner was 3 times my age. Now I am 20. How old is my partner? Let's think step by step.

OUTPUT  ✗

OUTPUT  ✓
63 years old.
When I was 3, my partner was 3×3 = 9, so 6 years older. Now I am 20, so my partner is 20 + 6 = 26.

Chỉ thêm "Let's think step by step" đã dẫn mô hình tới đáp án đúng. Kết hợp với few-shot cho bài phức tạp hơn.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
23

## Slide 24

THOUGHT GENERATION

Zero-Shot-CoT
Phiên bản CoT không cần ví dụ nào — chỉ cần thêm một câu "kích hoạt suy nghĩ".
Các câu "thought inducer":

PROMPT

PHỔ BIẾN NHẤT
A juggler has 16 balls. Half are golf balls, and half of the golf balls are blue. How many blue golf balls are there?
Let's think step by step.
"Let's think step by step."

BIẾN THỂ
"First, let's think about this logically…"
"Let's work this out step by step to be sure."

OUTPUT
16 balls, half are golf balls → 8 golf balls.
Half of those are blue → 4 blue golf balls.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
24

## Slide 25

THOUGHT GENERATION

Step-back Prompting
Hỏi một câu tổng quát liên quan trước, rồi đưa câu trả lời đó vào prompt cho câu hỏi cụ thể.

Kích hoạt kiến thức nền  mô hình "lùi một bước" để gọi lại nguyên lý chung
Giảm thiên lệch  tập trung nguyên tắc chung thay vì chi tiết cụ thể
Hợp bài phức tạp  suy luận, sáng tạo, thiết kế nhiều ràng buộc

BƯỚC 1 · Câu hỏi tổng quát
What are the key principles behind designing an engaging first-person shooter game level?

BƯỚC 2 · Câu hỏi cụ thể
Using those principles, design a challenging level set in an abandoned space station.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
25

## Slide 26

THOUGHT GENERATION

Thread-of-Thought (ThoT)
Một "thought inducer" cải tiến cho CoT — đặc biệt tốt với ngữ cảnh lớn và phức tạp.

Thay vì  "Let's think step by step."
Dùng câu dài hơn  vừa tóm tắt vừa phân tích theo từng phần
Hợp QA & retrieval  khi phải xử lý ngữ cảnh lớn, nhiều chi tiết

THOUGHT INDUCER (ThoT)
"Walk me through this context in manageable parts step by step, summarizing and analyzing as we go."

Cấu hình ThoT thường vượt các phương pháp khác khi ngữ cảnh dài và rối.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
26

## Slide 27

THOUGHT GENERATION

Tabular Chain-of-Thought (Tab-CoT)
Zero-Shot CoT buộc mô hình xuất suy luận dưới dạng bảng markdown — cấu trúc bảng giúp lập luận rõ ràng, chính xác hơn.

step

subquestion

process

result

CÂU HỎI
"a = 3, b = 6, what is 2*a + b^2?"

(yêu cầu xuất ra dạng bảng)

1

What is 2 * a?

2 * 3

6

2

What is b^2?

6 * 6

36
Bảng ép mô hình tách bài thành từng bước nhỏ, mỗi bước một dòng → giảm nhầm lẫn.

3

What is 2*a + b^2?

6 + 36

42
Đáp án cuối: 42 — rút ra rõ ràng từ dòng cuối của bảng.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
27

## Slide 28

THOUGHT GENERATION

Few-Shot CoT
Đưa nhiều ví dụ mà mỗi ví dụ KÈM sẵn chuỗi suy luận — còn gọi là Manual-CoT hoặc Golden-CoT.

Ví dụ có lời giải  mỗi exemplar trình bày cả các bước suy luận
Cải thiện mạnh  tốt hơn zero-shot-CoT cho bài phức tạp
Tên gọi khác  Manual-CoT / Golden-CoT

PROMPT
Q: Roger has 5 tennis balls. He buys 2 cans of 3 balls each. How many now?
A: 5 + (2 × 3) = 5 + 6 = 11. The answer is 11.

Q: A cafeteria had 23 apples, used 20, then bought 6 more. How many now?
A:

OUTPUT
23 − 20 = 3, then 3 + 6 = 9. The answer is 9.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
28

## Slide 29

THOUGHT GENERATION

Contrastive CoT Prompting
Đưa cả ví dụ với giải thích ĐÚNG và giải thích SAI — cho mô hình thấy cách KHÔNG nên suy luận.

Dạy cả đúng lẫn sai  mô hình học cách tránh lập luận sai
Hiệu quả  cải thiện Arithmetic Reasoning & Factual QA
Bổ trợ  như một nâng cấp chung cho CoT

VÍ DỤ ĐÚNG  ✓
Q: 5 balls + 2 cans × 3.
Reasoning: 2 × 3 = 6, then 5 + 6 = 11. ✓

VÍ DỤ SAI  ✗
Wrong reasoning: 5 + 2 = 7 (chỉ cộng số lon, bỏ qua số bóng mỗi lon). ✗
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
29

## Slide 30

THOUGHT GENERATION

Uncertainty-Routed CoT
Chạy mô hình nhiều lần để sinh nhiều chuỗi suy luận, rồi chỉ chấp nhận khi có đồng thuận cao.
Mục tiêu  kết hợp độ bền ensemble với kiểm tra độ tin cậy
Hiệu quả  giảm lỗi từ các chuỗi suy luận "thiếu tự tin"
Benchmark  cải thiện MMLU với cả GPT-4 và Gemini Ultra

BƯỚC 1
Sinh K chuỗi CoT đa dạng (K = 8 hoặc 32).

BƯỚC 2
Bỏ phiếu đa số trên đáp án cuối của mỗi chuỗi.

VƯỢT NGƯỠNG

KHÔNG ĐẠT
Đạt > 60% → chọn đáp án đa số.
Dưới ngưỡng → greedy decoding 1 lần.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
30

## Slide 31

THOUGHT GENERATION

Complexity-based Prompting
Hai điều chỉnh so với CoT, dựa trên giả định: chuỗi suy luận càng dài → chất lượng đáp án càng cao.

1 · Chọn ví dụ phức tạp

2 · Bỏ phiếu chuỗi dài

Đưa vào prompt những ví dụ phức tạp (dựa trên độ dài câu hỏi hoặc số bước suy luận cần thiết).
Khi suy luận: lấy nhiều chuỗi, chỉ bỏ phiếu đa số trong các chuỗi vượt một ngưỡng độ dài.
Kết quả trên 3 bộ dữ liệu toán (chỉ với 8 ví dụ):

58.5%
93.0%
42.5%
GSM8K
MultiArith
MathQA
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
31

## Slide 32

THOUGHT GENERATION

Active Prompting
Tìm đúng những ví dụ "khó" nhất để nhờ con người chú thích — tối ưu hoá công sức gán nhãn.

1

2

3

4
Sinh k đáp án
Tính độ bất định
Người chú thích
Suy luận lại

Cho LLM giải mỗi câu hỏi k lần (vd k = 5) với các bước trung gian.
Đo "disagreement" giữa k đáp án cho mỗi câu hỏi.
Chọn câu bất định nhất → người viết lại/gán nhãn chuẩn.
Dùng các exemplar vừa chú thích để suy luận câu mới.

Chỉ gán nhãn những câu hỏi mô hình "phân vân" nhất → hiệu quả cao với ít công chú thích.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
32

## Slide 33

THOUGHT GENERATION

Automatic CoT (Auto-CoT)
Dùng Zero-Shot-CoT để TỰ ĐỘNG sinh chuỗi suy luận, rồi ghép thành một Few-Shot CoT prompt cho mẫu test.

1 · Question Clustering

2 · Demonstration Sampling

Phân các câu hỏi trong tập dữ liệu thành một vài cụm (cluster) theo độ tương đồng.
Chọn một câu đại diện mỗi cụm, sinh chuỗi suy luận bằng Zero-Shot-CoT → ghép thành few-shot CoT.

Ưu điểm:  không cần con người viết chuỗi suy luận thủ công — tự động hoá toàn bộ việc tạo ví dụ CoT, vẫn giữ được chất lượng của few-shot CoT.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
33

## Slide 34

TỔNG KẾT

Chọn kỹ thuật prompt nào?
Bảng tra nhanh — nên dùng kỹ thuật nào cho từng loại nhu cầu.

Kỹ thuật

Khi nào dùng

Zero-shot

Tác vụ đơn giản, mô tả rõ ràng, không cần ví dụ

Few-shot

Cần mô hình bám đúng một khuôn mẫu/định dạng

Role / Style

Cần giọng điệu, phong cách hoặc chuyên môn cụ thể

Chain-of-Thought

Bài toán cần suy luận nhiều bước (toán, logic)

Zero-Shot-CoT

Cần suy luận nhanh mà không có ví dụ sẵn

Step-back

Bài phức tạp cần kích hoạt kiến thức nền

Uncertainty-Routed CoT

Cần độ tin cậy cao, chấp nhận chi phí nhiều lần chạy

Auto-CoT / Active

Muốn tự động hoá việc tạo/chọn ví dụ suy luận
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
34

## Slide 35

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO  ·  PROMPT ENGINEERING

Q&A

Hỏi đáp  ·  Thảo luận

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
