# Buổi 5 – Agentic AI

## Slide 1

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO

Agentic AI
Xây dựng hệ thống tác tử AI — từ một agent đến đa agent
Thiết kế, công cụ, điều phối, bộ nhớ và giao thức MCP

Agent

Tools

Orchestration

Memory

Multi-Agent

MCP
TS. Đặng Văn Thìn   ·   Trường Đại học Công nghệ Thông tin, ĐHQG-HCM

## Slide 2

NỘI DUNG

Chương trình buổi học
Từ nền tảng một agent đến hệ đa agent và các giao thức kết nối.
1 · Agent System
4 · Knowledge & Memory

AI agent là gì, năng lực, khác RAG thế nào
Context engineering & Agentic RAG
2 · Thiết kế Agent Systems
5 · Multi-Agent System

Model selection, Tools, MCP
Các mẫu điều phối đa agent
3 · Orchestration
6 · MCP & Agent2Agent

Reflex, ReAct, Planner, Reflection…
Giao thức kết nối công cụ & agent

AI agent = hệ thống cảm nhận môi trường, suy luận về mục tiêu và hành động để đạt mục tiêu — tự chủ hoặc tương tác.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
2

## Slide 3

PHẦN 1

Agent System

AI agent là gì, vì sao cần quan tâm, khác gì RAG, và các framework để xây dựng.

## Slide 4

AGENT SYSTEM

AI Agent là gì?

Một AI agent là hệ thống có thể cảm nhận môi trường, suy luận về mục tiêu và hành động để đạt mục tiêu — tự chủ hoặc tương tác.
Từ khoá:

Autonomous

Intelligent systems

Independent analysis

Goal-oriented

Adaptive behavior

Environment interpretation

Context-driven decisions

Khác với chương trình thông thường: agent hành động ĐỘC LẬP — tự Phân tích → Suy luận → Quyết định → Hành động.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
4

## Slide 5

AGENT SYSTEM

Vì sao cần quan tâm đến AI Agents?

1 · AI tiến bộ nhanh

2 · Foundation models tạo nền cho agent

LLM thế hệ mới  GPT-5/6, Claude, Gemini Ultra… mở rộng mạnh khả năng AI
Nâng tầm hiệu năng  suy luận phức tạp, phân tích, tạo nội dung
NLU  hiểu chỉ dẫn tự nhiên, phản hồi trực quan
Context-Aware  giữ ngữ cảnh hội thoại qua tương tác dài
Structured Generation  sinh text, code, báo cáo, đầu ra có cấu trúc

Khi foundation models đủ mạnh, ta có thể giao cho chúng QUYỀN TỰ CHỦ hành động → sinh ra AI agent.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
5

## Slide 6

AGENT SYSTEM

Năng lực của LLM-Agent
LLM là "bộ não"; quanh nó là các năng lực biến LLM thành một agent hành động.

Hiểu ngôn ngữ (NLU)
Suy luận & lập kế hoạch
Dùng công cụ

Diễn giải chỉ dẫn, trích ý định, nắm ngữ cảnh người dùng.
Chia nhỏ tác vụ, suy luận nhiều bước, lập trình tự hành động.
Gọi API, tìm kiếm, tính toán — mở rộng ra ngoài tri thức sẵn có.

Tri thức (RAG)
Bộ nhớ
Hành động

Truy hồi tài liệu, dữ liệu ngoài để trả lời chính xác, cập nhật.
Ghi nhớ lịch sử tương tác, giữ liên tục qua lượt & phiên.
Thực thi tác vụ trong môi trường, trả kết quả có thể hành động.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
6

## Slide 7

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> CAPABILITIES OF AN LLM-POWERED AGENT
> Dynami
> —@:. Pari —— me
> Fp aor, ch n8 => "-
> I +
> k¿ —- oe pp ae
> eae Atenat ( —V 5)
> Updates
> autonomously —
> Contextual interpretation and decision making Tooluse Adaptive planning
> Navigating ambiguous situations without Calling other software to retrieve Planning and executing complex,
> exhaustive preprogramming information or take actions multistep actions autonomously
> Ỷ
> =): 4»
> =e
> ANALYSIS
> CO-PROCESSOR
> Multimodal information synthesis
> Performing intricate analyses of image, audio, or video data at scale
> Information summarization
> Rapidly processing extensive documents, extracting key insights,
> aiding legal analysis, research synthesis, and content curation
> AUTOMATION HUMAN FOCUS
> Routine task automation
> Efficiently handling repetitive activities in customer service and
> administrative workflows, freeing human workers for nuanced tasks
> Code generation
> Writing and executing code and writing unit tests
> Management of unstructured data <>
> Interpreting and responding intelligently to unstructured
> texts such as emails, documents, logs, and reports

## Slide 8

AGENT SYSTEM

Phân biệt RAG và AI Agent

RAG trả lời; Agent hành động. Trong agent, RAG trở thành một công cụ truy hồi tri thức.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
7

## Slide 9

AGENT SYSTEM

Ứng dụng thực tế & use cases

Customer Support
Coding Assistant
Research & Analysis

Trợ lý tự giải quyết yêu cầu, tra cứu & thao tác hệ thống.
Viết, sửa, refactor code; chạy công cụ & kiểm thử.
Thu thập, tổng hợp thông tin đa nguồn, lập báo cáo.

Data Analysis
Automation
Personal Assistant

Truy vấn dữ liệu, phân tích, trực quan hoá tự động.
Tự động hoá quy trình nhiều bước, tích hợp nhiều hệ thống.
Lịch, email, tác vụ cá nhân — thực thi thay người dùng.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
8

## Slide 10

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> +c| PRACTICAL APPLICATIONS AND USE CASES
> OF AUTONOMOUS AGENTS.
> FINANCIAL SERVICES AGENT
> @® @ ®
> ASSIST ACCOUNT MANAGEMENT, LOAN.
> ‘PROCESSING, FRAUD INVESTIGATION,
> AGENT SYSTEMS. PORTFOLIO REBALANCING.
> (Evaluation Systems in
> Public GitHub Repo)
> FREQUENTTY TURN BACK To THESE ONES SIẾY
> 8 | —= ee a Ve
> UATE SUPPERS FORECAST DEAN, ez Z - = NSS .
> tớ ZA — SS
> REGISTER PATIENTS, VERIFY INSURANCE, 4/7
> SSESS SYMPTOMS, SCHEDULE APPOINTMENTS, 7. 55
> ‘MANAGE DISRUPTIONS. ‘COORDINATE REFERRALS. 22
> os
> MANAGE USER ACCESS,
> TROUBLESHOOT NETWORKS,
> DEPLOY UPOATES. RESPOND
> ‘TO SECURITY INCIDENTS,

## Slide 11

AGENT SYSTEM

Workflow & Agent khác code truyền thống
Ba mức độ "động" trong cách điều khiển luồng xử lý.

Code truyền thống
Workflows
Agents

Logic cố định do lập trình viên viết. Hoàn toàn xác định (deterministic), dễ đoán, nhưng cứng nhắc.
Chuỗi bước LLM định trước (prompt chaining, routing). Có LLM nhưng đường đi do con người thiết kế sẵn.
LLM TỰ quyết định bước kế tiếp & công cụ lúc chạy. Linh hoạt nhất, thích ứng — nhưng khó đoán & khó chặn hơn.

Quy tắc: dùng mức ÍT ĐỘNG nhất đủ giải quyết bài toán — code/workflow khi đủ, agent khi thực sự cần tự chủ.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
9

## Slide 12

AGENT SYSTEM

Các Agentic Framework phổ biến

Framework

Điểm mạnh

Đánh đổi

Hợp với

LangGraph

Điều phối dạng graph, node module, kiểm soát luồng rõ

Phải tự viết planning, memory; yếu multi-agent

Single-agent, workflow có cấu trúc

AutoGen

Điều phối đa agent, vai trò động, nhắn tin giữa agent

Thiết lập nặng, phức tạp cho việc đơn giản

Hội thoại đa agent, manager–worker

CrewAI

API đơn giản, prototyping nhanh, điều phối theo task

Ít tuỳ biến, kiểm soát điều phối hạn chế

Prototype nhanh, trợ lý, support agent

OpenAI Agents SDK

Tích hợp tool sẵn, function calling an toàn, memory

Vendor lock-in, phụ thuộc hệ OpenAI

Đội dùng OpenAI API, build nhanh lên production
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
10

## Slide 13

PHẦN 2

Thiết kế Agent Systems

Bốn trụ cột: chọn foundation model, cung cấp công cụ, cơ chế bộ nhớ, và năng lực lập kế hoạch.

## Slide 14

THIẾT KẾ
Thiết kế một Agent System

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> Single Agent
> Characteristics
> Versatile capabilities for various
> application tasks.
> High task-solving performance in
> diverse contexts.
> Typical Scenarios
> Task-oriented: Assisting users in
> daily tasks (e.g., comprehension
> & task decomposition).
> Innovation-oriented: Autonomous
> exploration in scientific fields.
> Lifecycle-oriented: Continuous
> learning and skill development
> for long-term survival.
> Multi-Agent
> Characteristics
> Cooperative or adversarial
> interactions for advancement.
> Agents work together or
> compete to improve results.
> Typical Scenarios
> Cooperative Interaction: Agents
> collaborate, either orderly or
> disorderly, toward common
> goals.
> Adversarial Interaction:
> Competitive dynamics for
> individual performance
> enhancement.
> Human-Agent Interaction
> Characteristics
> Human feedback enhances
> agent task efficiency and safety.
> Agents improve service quality
> for human users.
> Typical Scenarios
> Instructor-Executor Paradigm:
> Humans give instructions; agents
> execute tasks.
> Equal Partnership Paradigm:
> Agents engage empathetically
> and collaborate with humans.

## Slide 15

THIẾT KẾ

Thiết kế một Agent System
Mục tiêu: xây agent có năng lực, hiệu quả, thích ứng — vận hành trong môi trường động & phức tạp.

Foundation Model
Tools

Chọn mô hình phù hợp — quyết định hiểu input, sinh output, thích ứng.
Cung cấp công cụ ngoài để hành động ngoài tri thức sẵn có.

Memory
Planning & Reasoning

Cơ chế bộ nhớ để giữ ngữ cảnh & lịch sử qua lượt/phiên.
Chia nhỏ tác vụ, suy luận nhiều bước, lập trình tự hành động.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
12

## Slide 16

THIẾT KẾ

Model Selection — chọn mô hình

Mô hình quyết định gì

Yếu tố cần cân bằng

Hiểu input  cách agent diễn giải yêu cầu
Sinh output  chất lượng & dạng câu trả lời
Thích ứng  ra quyết định, học & suy luận trong môi trường
Ảnh hưởng hệ thống  performance, scalability, latency, cost
Độ phức tạp tác vụ  đơn giản hay nhiều bước
Loại dữ liệu đầu vào  text, bảng, đa phương thức
Ràng buộc hạ tầng  tài nguyên, chi phí vận hành
Tốc độ vs chính xác  vs khả năng tổng quát hoá
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
13

## Slide 17

THIẾT KẾ

So sánh mô hình
Open-source vs Proprietary

Loại

Ví dụ

Lợi ích

Thách thức

Open Source

Llama, DeepSeek

Minh bạch; fine-tune; chạy hạ tầng riêng; không phí license

Cần kỹ thuật; tự quản hạ tầng

Proprietary

GPT-5, Claude, Cohere

API dễ tích hợp; hạ tầng quản lý sẵn; triển khai nhanh

Ít tuỳ biến; trả phí theo dùng
Pretrained vs Custom-Trained

Loại

Mô tả

Use cases

Ưu điểm

Pretrained

Huấn luyện dữ liệu chung

Tác vụ tổng quát; prototype nhanh

Nhanh, baseline mạnh, cải thiện qua prompt/fine-tune

Custom-Trained

Huấn luyện dữ liệu domain

Y tế, luật, hỗ trợ kỹ thuật

Chuyên môn cao, chính xác, hiểu ngữ cảnh tốt hơn
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
14

## Slide 18

THIẾT KẾ

Tools — ba nhóm công cụ
Công cụ được chọn theo tác vụ của agent, chia thành ba nhóm chính.

Local tools
API-based tools
Model Context Protocol (MCP)

Thực thi nội bộ, không phụ thuộc ngoài, logic rule-based. VD: tính toán, truy vấn DB local, quy tắc duyệt/từ chối.
Tích hợp dịch vụ ngoài, dữ liệu thời gian thực. VD: Weather API, Stock price API, mạng xã hội, DB ngoài.
Tiêm ngữ cảnh chuẩn hoá, schema chuẩn, giao ngữ cảnh thời gian thực. Giảm gọi tool thừa, giữ state.

Chọn đúng nhóm công cụ giúp agent hành động hiệu quả & chính xác trong nhiều điều kiện khác nhau.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
15

## Slide 19

THIẾT KẾ

Model Context Protocol (MCP)
Một chuẩn để "tiêm" ngữ cảnh và công cụ vào model một cách thống nhất.
Standardized context schema  ngữ cảnh được mô tả theo một lược đồ chuẩn, nhất quán
Real-time context delivery  giao ngữ cảnh/ cập nhật theo thời gian thực cho model
Pass external knowledge  truyền tri thức ngoài, bộ nhớ & trạng thái, metadata tác vụ
Lợi ích  giảm gọi tool thừa, giữ state hội thoại, tăng nhận thức tình huống, hỗ trợ suy luận

VÍ DỤ · ngữ cảnh người dùng
User: "Tôi tên Nam, 22 tuổi, học IT ở Hà Nội."
Hỏi: "Tôi học gì?"  →  agent dùng ngữ cảnh đã tiêm → "Bạn học IT."

VÍ DỤ · cập nhật thời gian thực
User: "Laptop còn hàng không?"  →  MCP tiêm dữ liệu kho thời gian thực → trả lời theo tồn kho hiện tại.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
16

## Slide 20

THIẾT KẾ

Tool Integration & Modularity
Tool nên được thiết kế như module độc lập, tự chứa — thêm/sửa/thay mà không ảnh hưởng phần khác.
Độc lập & tự chứa  mỗi tool chạy riêng, có thể thêm/cập nhật/thay thế dễ dàng
Linh hoạt & mở rộng  mở rộng chức năng theo thời gian mà không phá vỡ hệ thống
Dễ bảo trì  tích hợp, nâng cấp và sửa lỗi gọn gàng

Ví dụ: chatbot CSKH bắt đầu với tool cơ bản, sau thêm "dispute resolution" hay "troubleshooting" mà không hỏng hệ thống cũ.

Ý chính: Modularity đảm bảo tích hợp, nâng cấp và bảo trì công cụ của agent luôn dễ dàng.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
17

## Slide 21

PHẦN 3

Orchestration

Điều phối công cụ, ngữ cảnh và kế hoạch — và các loại agent từ phản xạ đơn giản đến suy luận sâu.

## Slide 22

ORCHESTRATION

Orchestration là gì?
Orchestration = điều phối công cụ, ngữ cảnh và kế hoạch để giải quyết tác vụ phức tạp một cách hiệu quả.
Chọn đúng công cụ  và xây đúng ngữ cảnh cho mỗi lời gọi model
Tác vụ đơn giản  chỉ cần một tool và rất ít ngữ cảnh
Tác vụ phức tạp  cần planning, memory retrieval và lắp ráp ngữ cảnh động

Orchestration tốt giúp agent xử lý các workflow thực tế nhiều bước một cách hiệu quả và đáng tin cậy.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
19

## Slide 23

ORCHESTRATION

Các loại Agent

Reflex Agents
ReAct Agents
Planner-Executor

Input → action, không suy luận. Quy tắc "if-condition → action", nhanh, dễ đoán; không xử lý multi-step.
Thought → Action → Observation → lặp. Chia bước, suy luận minh bạch (chain of thought).
Hai pha: Planning (lập kế hoạch) + Execution (thực thi). Tách suy luận khỏi hành động.

Query-Decomposition
Reflection Agents
Deep Research

Chia câu hỏi thành câu hỏi con (Self-Ask), truy hồi từng phần rồi gộp kết quả.
Action → Reflection → Correction. Tự phát hiện lỗi, điều chỉnh kế hoạch.
Kết hợp nhiều pattern cho điều tra mở, phức tạp: plan → decompose → tool → synthesize.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
20

## Slide 24

ORCHESTRATION

ReFlex Agents

Reflex Agent

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> Key Points
> * Direct input > action mapping with no internal reasoning
> trace
> ¢ Use “if-condition > action” rules to trigger tools
> ¢ Immediate tool execution when predefined conditions are
> detected
> ¢ Low latency and predictable performance
> Typical Use Cases
> * Keyword-based routing
> » Single-step data lookups
> * Basic automation (e.g., If X > call tool Y)
> Limitation
> Cannot handle multi-step reasoning or tasks requiring deeper
> context
> Agent
> Sensors
> What the world
> is right now
> Condition-
> action rules
> ‘What action |
> should do now
> Actuators
> Percepts
> ‘Actions
> 3U9U1u04JAUS

## Slide 25

ORCHESTRATION

ReAct Agents
Khái niệm: Thought → Action → Observation → lặp lại cho đến khi có câu trả lời.

Thought
suy nghĩ

Action
gọi công cụ

Observation
quan sát kết quả
↑ lặp lại cho đến khi đủ thông tin → Answer

Đặc điểm

Biến thể & use case

Chia bước  tách tác vụ phức tạp thành bước nhỏ
Thích ứng  điều chỉnh quyết định theo kết quả trung gian
Minh bạch  để lại reasoning trace (chain of thought)
ZERO_SHOT_REACT  một prompt kèm tool, LLM tự chọn tool
CHAT_ZERO_SHOT_REACT  kèm lịch sử hội thoại để định hướng
Hợp với  phân tích dữ liệu động, tổng hợp đa nguồn, troubleshooting
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
21

## Slide 26

ORCHESTRATION

Planner-Executor & Query-Decomposition

Query-Decomposition

Planner-Executor

Self-Ask pattern  sinh câu hỏi phụ → gọi search/tool → thu thông tin → lặp
Tổng hợp  gộp kết quả các câu hỏi con thành câu trả lời cuối
Hợp với  câu hỏi phức tạp cần nhiều mẩu thông tin
Hai pha  Planning (sinh kế hoạch nhiều bước) + Execution (thực thi bằng tool)
Tách bạch  planner lo suy luận dài hạn, executor lo hành động
Ưu điểm  phân rã rõ ràng, dễ debug, tiết kiệm (model lớn plan, nhỏ execute)
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
22

## Slide 27

ORCHESTRATION

Reflection & Deep Research

Reflection Agents

Deep Research

Vòng lặp  Action → Reflection → Correction → Continue
Mở rộng ReAct  thêm tự phản tỉnh sau mỗi hành động
Ưu điểm  phát hiện lỗi sớm, chống lan lỗi, bám mục tiêu tốt hơn
Cho điều tra mở  bài toán phức tạp, nhiều khía cạnh
Kết hợp pattern  Planning → Query Decomposition → Tool → Reflection & Synthesis
Kết quả  thu thập, phân tích & tổng hợp tri thức thành insight
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
23

## Slide 28

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> Rakesh Gohel in}
> @rokeshgohel01
> ReAct Agent
> A reasoning and acting
> framework where an agent
> alternates between reasoning
> (using LLMs) and acting (using
> tools like Google or email).
> Used by: Most Al Agent Products
> Í  Ì Reason
> CodeAct Agent
> The CodeAct architecture by Manus Al
> allows agents to autonomously
> execute Python code instead of using
> JSON, enabling them to handle
> complex tasks more efficiently.
> Used by: % manus
> Agentic Design Patterns
> Modern Tool use
> Enables agents to leverage
> tools like Kagi Search, AWS
> and others using MCP for
> enhanced functionality with
> very little code execution.
> Used by: §1 CURSOR
> Action *-*—> CodeAct &
> Result a ae -
> ưng SB f †hnk Query Agent output
> ut Tools a H
> 4È 6G User &3 ¢ Environment MCP Server] MCPServer2
> output + M Agent l Tart fant
> LIM2 Query + search
> kagi Cloud aws
> Action Observation ——s Outcome —
> Self-Reflection Multi-Agent workflow Agentic RAG
> Self-Reflection or Reflexion
> involves self-evaluating
> outputs, using feedback to
> identify errors, and iteratively
> improving via learning or
> critiques, enabling adaptation.
> Used by: ‡”š Open Serve Al
> ab <ememory
> Main €-Tools
> LLM
> “` (First draft
> Result
> + No
> Generator
> ® Quey
> critique
> ‘A Multi-Agent Workflow is a
> collaborative system where multiple
> specialized agents work together to
> build a compressive output with
> greater precision than single
> architectures.
> Used by: Gemini Deep Research
> @
> & €® sMemory
> ——
> É®®reols
> Query £ Agent =~!
> @ S-agent! — @s-Agentn
> Sy bẻ
> Output C®—* 4 Aggregator LLM
> Agentic RAG involves AI
> agents retrieving and
> evaluating relevant data to
> generate context-aware and
> well reasoned output using
> memory and tools.
> Used by: ý perplexity
> Query Agent -
> =
> Vector
> ob
> Output
> Lie
> ‘Generator

## Slide 29

PHẦN 4

Knowledge & Memory

Agent cần tri thức (knowledge) để biết và bộ nhớ (memory) để nhớ — nền cho Agentic RAG.

## Slide 30

KNOWLEDGE & MEMORY

Vì sao agent cần knowledge & memory?
Agent phải hành động, truy cập thông tin và nhớ các tương tác trước.

Knowledge

Memory

Là gì  thông tin NGOÀI trọng số của model
Cách làm  thường dùng Retrieval-Augmented Generation (RAG)
Ví dụ  specs kỹ thuật, tài liệu chính sách, catalog, log hệ thống
Là gì  lưu lịch sử tương tác của agent
Gồm  message trước, tool output, cập nhật trạng thái hệ thống
Vai trò  giữ liên tục qua các lượt và phiên làm việc

Knowledge = "biết điều mới ngoài model"; Memory = "nhớ điều đã xảy ra". Cả hai cùng giúp agent nhất quán & hữu ích.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
25

## Slide 31

KNOWLEDGE & MEMORY

Memory & Context Engineering
Context Engineering: chọn lọc, cấu trúc và lắp ráp input vào context window để có đầu ra tốt hơn.

Memory

Context Engineering

LƯU TRỮ tri thức, lịch sử và dữ kiện — nguồn thông tin của agent.
CHỌN & TIÊM thông tin liên quan vào prompt — quyết định dùng thông tin ra sao.

Ý chính: Memory CUNG CẤP thông tin, còn Context Engineering quyết định thông tin đó được DÙNG như thế nào.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
26

## Slide 32

KNOWLEDGE & MEMORY

Agentic RAG
Agent tự điều khiển truy hồi: chấm điểm tài liệu, viết lại truy vấn, chọn web search, và lặp khi cần.
↑ loop: viết lại/truy hồi lại cho đến khi đủ bằng chứng

Rewrite / Web search
không liên quan
Grade
relevance?

Query

Retrieve
liên quan

Generate

Answer

Khác RAG tĩnh: agent tự ĐÁNH GIÁ bằng chứng và SỬA SAI (rewrite, đổi nguồn) — gần với Corrective/Adaptive RAG.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
27

## Slide 33

KNOWLEDGE & MEMORY

Chọn chiến lược RAG cho agent
Không phải lúc nào cũng cần truy hồi — chọn mức phức tạp phù hợp với câu hỏi.

Không truy hồi
Simple RAG
Agentic / Adaptive RAG

Câu hỏi model đã biết (fact phổ biến) → trả lời trực tiếp, tiết kiệm chi phí & độ trễ.
Cần ít ngữ cảnh → truy hồi một lần (top-K) rồi sinh câu trả lời.
Câu hỏi phức tạp → agent chấm điểm, viết lại truy vấn, đa nguồn, lặp để đảm bảo chính xác.

Phân loại độ phức tạp truy vấn trước, rồi mới chọn chiến lược — cân bằng chi phí, độ trễ và độ chính xác.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
28

## Slide 34

KNOWLEDGE & MEMORY

RAG vs AI Agent vs Agentic RAG

RAG
AI Agent
Agentic RAG

Retrieve → Generate cố định. Trả lời câu hỏi dựa trên tri thức ngoài. Không tự quyết hành động.
Reason → Act với công cụ. Tự chủ hoàn thành tác vụ; truy hồi chỉ là một trong nhiều công cụ.
Agent ĐIỀU KHIỂN truy hồi: chấm điểm, viết lại query, đa nguồn, lặp — kết hợp sức mạnh của cả hai.

RAG = trả lời · Agent = hành động · Agentic RAG = agent điều phối truy hồi một cách thông minh.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
29

## Slide 35

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> Rewrite the Do I need
> initial query more details?
> Agentic
> RAG
> LLM Agent
> bà
> Which source
> will help?
> Response LLM
> Is the answer
> relevant?
> Retrieved i, =a
> context g > APIs
> +
> : Updated
> Final response đớn
> Zz

## Slide 36

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> AI Agent RAG Architectures
> 6 Types of Framework for Production Reliability
> O1. Hybrid RAG
> key |
> ==—==
> [B Keyword Search
> S VectorSearch
> A Rank + Merge
> !
> Answer
> 02) Agentic RAG
> 3 User Query
> © AoertPiansRetieval
> a
> X Tootcas/Data Sources
> ‘29 Re-queryitieeded
> $ GaneneAnsver
> 03) Graph RAG
> Query |
> elatonships
> u
> Context Across
> Connected Records
> oe
> O Answer
> ‘ollow to learn everytl
> (Oe
> Quality
> Data
> g about Al Agents | J
> User Query &
> Intent Analysis
> a
> Audit Routing kí
> Controller «
> Model
> Training
> Governed Data À
> = os"
> Deployment
> = Access
> S ) rerisson
> Blas Check
> Ponts
> {Lineage for
> 3® Explainability °*
> ¬ —
> Monlterin
> th s
> BOF Access AlModel lạC
> Control AeessRlse
> Integration Enabling
> Layer Technology
> “.. & & &
> Cross-Cutting Considerations
> Quality &
> Reliability
> Governance &
> ‘Compliance
> + Dataquaty checks
> + Guyngaie
> + Humanovesight
> 'Observgbility &
> Feedback
> Latency & Cost
> Tradeotts
> my newsletter at newsletter.rakeshgohel.co
> 04) Self-RAG
> SUser query
> tượng On ®
> <a :
> ® Retrieve °
> $
> ÔCmsssvusse
> ED ¿
> —
> [ 05) Adaptive RAG
> 2 User Query
> Complex
> ees a
> se
> a
> mọc <ấwe``
> €ampley?
> Lightweight Serene
> 4 Generate Answer
> [06| Corrective RAG
> User Query
> †— %2
> ARaee le
> M
> 0a Re-coieve
> wits
> ‘#Senerate Answer

## Slide 37

> *Nội dung trích từ hình ảnh (OCR, có thể sai sót nhỏ):*
>
> “
> Rakesh Gohel in]
> @rakeshgohel0!
> RAG vs Agentic RAG
> Al Agent
> Retrieved Info
> User
> Planning
> a)
> quay +++ 3)
> Agent
> + Query
> + system Prompt
> Augmented output
> bata Sources
> Output 4 3¥ Large Language Model
> c4
> Generation
> Si) @rokeshgohel01
> Agentic RAG
> ReACT | Cot
> Local
> Pianning tk _¬) Pe
> genet servers 1)” &B @ Sources
> . Seoreh Engh search
> “vy @ xe 2. i Servers
> “S2” Agent2 koại
> & 3...
> agent lA sec SôrVers
> output <¢—| 4 3Š cenerative Model

## Slide 38

PHẦN 5

Multi-Agent System

Nhiều agent tự chủ phối hợp trong môi trường chung — và các mẫu điều phối để chúng làm việc cùng nhau.

## Slide 39

MULTI-AGENT

Multi-Agent System (MAS) là gì?
MAS gồm nhiều agent/robot tự chủ làm việc cùng nhau trong môi trường chung để giải tác vụ khó cho một hệ đơn.

Autonomy
Interaction

Mỗi agent tự ra quyết định, hành động độc lập hướng mục tiêu chung hoặc riêng.
Agent giao tiếp để phối hợp hành động, chia sẻ thông tin, hoặc cạnh tranh.

Local View
Structure

Không agent nào có cái nhìn TOÀN CỤC về hệ thống/môi trường.
Có thể cooperative (cùng mục tiêu) hoặc competitive (mỗi agent vì mình).
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
31

## Slide 40

MULTI-AGENT

Các mẫu điều phối đa agent
Bảy mẫu điều phối — từ tuyến tính cố định đến cộng tác động.

Sequential
Parallel
Hierarchical
Event-driven

Pipeline tuyến tính, thứ tự cố định.
Chạy song song, gộp kết quả.
Cây: manager → specialist.
Phản ứng theo sự kiện/trigger.

Collaborative
Debate
Hybrid

Chọn mẫu theo độ phức tạp tác vụ, hiệu năng, tài nguyên và khả năng chịu lỗi.

Thương lượng, phối hợp động.
Nhiều agent tranh luận → kết luận tốt hơn.
Kết hợp nhiều mẫu cho workflow thực tế.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
32

## Slide 41

MULTI-AGENT · MẪU ĐIỀU PHỐI

Sequential & Parallel

Sequential orchestration

Parallel orchestration

Ý chính  workflow tuyến tính, thứ tự định trước (pipeline)
Cách chạy  agent chuyền output từng bước; dễ theo dõi, dễ đoán
Hợp với  content creation (research→outline→draft→review→publish), data pipeline
Ý chính  nhiều agent chạy đồng thời rồi gộp kết quả
Lợi ích  tăng tốc, throughput cao, đa góc nhìn
Hai cách  same-input nhiều agent (voting) · task decomposition (chia việc)
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
33

## Slide 42

MULTI-AGENT · MẪU ĐIỀU PHỐI

Hierarchical & Event-driven

Hierarchical orchestration

Event-driven orchestration

Ý chính  cây agent: cấp cao quản lý cấp thấp (manager → specialist)
Đặc điểm  delegation có cấu trúc, nhiều mức abstraction
Hợp với  project management, research coordination, bài toán nhiều tầng
Ý chính  agent phản ứng theo event / thay đổi trạng thái
Đặc điểm  không thứ tự cố định — hành động theo trigger; real-time
Hợp với  monitoring, xử lý thời gian thực, môi trường thay đổi liên tục
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
34

## Slide 43

MULTI-AGENT · MẪU ĐIỀU PHỐI

Collaborative & Multi-agent Debate

Collaborative orchestration

Multi-agent Debate

Ý chính  agent giao tiếp & phối hợp động để cùng giải bài toán
Đặc điểm  thương lượng, chia sẻ ý tưởng; giải pháp emergent, không cố định
Hợp với  bài toán mở, sáng tạo, nghiên cứu nâng cao, xây đồng thuận
Ý chính  nhiều agent tranh luận / phản biện lẫn nhau
Lợi ích  kết luận chất lượng hơn, giảm lỗi & thiên kiến của một agent
Cơ chế  mỗi agent đưa lập luận → đánh giá chéo → hội tụ đáp án
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
35

## Slide 44

MULTI-AGENT · MẪU ĐIỀU PHỐI

Hybrid orchestration
Kết hợp nhiều mẫu điều phối để xử lý workflow thực tế phức tạp.

Sequential cho luồng chính
Parallel cho validation

xương sống của quy trình xử lý.
kiểm tra/sub-task song song để tăng tốc.

Hierarchical để kiểm soát
Event-driven cho ngoại lệ

điều phối có cấu trúc, phân quyền.
phản ứng linh hoạt với tình huống bất thường.

Hybrid mang lại linh hoạt & thích ứng, tối ưu đồng thời hiệu năng và độ tin cậy cho hệ thống thực tế.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
36

## Slide 45

MULTI-AGENT

Chọn mẫu điều phối nào?
Lựa chọn tuỳ nhu cầu tác vụ, hiệu năng và ràng buộc hệ thống.

Yếu tố

Gợi ý lựa chọn

Độ phức tạp tác vụ

Đơn giản → Sequential; phức tạp → Hierarchical / Collaborative

Yêu cầu hiệu năng

Tốc độ → Parallel; nhất quán → Sequential

Ràng buộc tài nguyên

Parallel & Hierarchical tốn compute/memory hơn

Khả năng chịu lỗi

Parallel & Event-driven bền hơn; Sequential kém chịu lỗi

Debug & bảo trì

Sequential dễ nhất; Collaborative phức tạp nhất
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
37

## Slide 46

PHẦN 6

MCP & Agent2Agent

Hai giao thức mở: MCP kết nối agent với công cụ/dữ liệu; A2A kết nối agent với agent.

## Slide 47

MCP

Model Context Protocol (MCP) là gì?
MCP (Anthropic, 2024) — chuẩn MỞ để kết nối LLM/agent với công cụ & dữ liệu ngoài một cách thống nhất. Ví như "USB-C cho AI".

Chuẩn hoá
Tái sử dụng

Một giao thức chung thay vì tích hợp riêng cho từng công cụ.
Viết MCP server một lần, dùng được với nhiều host/agent.

Liên thông
Bảo mật

Đổi model/host dễ dàng; hệ sinh thái server mở rộng.
Kiểm soát quyền truy cập, cô lập giữa host và nguồn dữ liệu.

MCP giải quyết bài toán "tích hợp M model × N tool" — chuẩn hoá để agent gọi công cụ/dữ liệu theo một cách duy nhất.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
39

## Slide 48

MCP

Kiến trúc MCP
Host (ứng dụng LLM) chứa MCP Client, kết nối tới các MCP Server expose công cụ & dữ liệu.

Host
ứng dụng LLM (Claude Desktop, IDE…)

MCP Server
expose năng lực

Data / API
DB, file, dịch vụ ngoài

MCP Client

MCP Server cung cấp 3 primitive:

Tools
Resources
Prompts

Hàm/chức năng mà LLM có thể gọi (vd query DB, gửi email).
Dữ liệu/ngữ cảnh chỉ đọc để đưa vào context (file, record).
Mẫu prompt/định nghĩa quy trình tái sử dụng được.
Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
40

## Slide 49

MCP

Triển khai công cụ với MCP & Manifest
1 · Định nghĩa tool  khai báo name, description và input schema trên MCP server
2 · Khai báo capabilities  server công bố các tools / resources / prompts nó cung cấp
3 · Discover & gọi  host/client phát hiện server, đọc manifest rồi gọi tool khi cần
Manifest  mô tả server (tên, version, tools, resources, prompts) để host biết nó làm được gì

tool schema
{
  "name": "get_weather",
  "description": "Lấy thời tiết hiện tại",
  "inputSchema": {
    "type": "object",
    "properties": {
      "city": { "type": "string" }
    },
    "required": ["city"]
  }
}

Nhờ schema & manifest chuẩn hoá, host có thể TỰ phát hiện và dùng công cụ mới mà không cần sửa code tích hợp.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
41

## Slide 50

MCP

Lợi ích & tương lai của MCP

Standardization
Reusability

Một chuẩn chung cho mọi công cụ — bớt code tích hợp riêng lẻ.
Server viết một lần, dùng lại trên nhiều host & agent khác nhau.

Interoperability
Security

Đổi model/nhà cung cấp dễ dàng; giảm vendor lock-in.
Kiểm soát quyền, cô lập truy cập, minh bạch hành vi công cụ.

Tương lai: hệ sinh thái MCP server mở rộng (enterprise, SaaS), kết hợp với A2A để xây mạng lưới agent & công cụ liên thông.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
42

## Slide 51

AGENT2AGENT

Agent2Agent (A2A) Protocol
A2A (Google, 2025) — giao thức mở để các agent (khác nền tảng/nhà cung cấp) GIAO TIẾP & phối hợp với nhau.

MCP — Agent ↔ Công cụ

A2A — Agent ↔ Agent

Kết nối  agent với tools, dữ liệu, dịch vụ ngoài
Mục tiêu  chuẩn hoá cách agent DÙNG công cụ
Kết nối  agent với agent khác (giao việc, phối hợp)
Agent Card  mỗi agent công bố năng lực của mình
Trao đổi  task & message theo chuẩn, bất kể nền tảng

MCP + A2A bổ trợ nhau: MCP cho agent dùng công cụ, A2A cho agent cộng tác — nền cho hệ đa agent liên thông.

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
43

## Slide 52

KỸ THUẬT LẬP TRÌNH TRÍ TUỆ NHÂN TẠO  ·  AGENTIC AI

Q&A

Hỏi đáp  ·  Thảo luận

Các kỹ thuật lập trình trong Trí tuệ nhân tạo  ·  Trường Đại học Công nghệ Thông tin, ĐHQG-HCM
