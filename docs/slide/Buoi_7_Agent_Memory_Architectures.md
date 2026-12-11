# Buổi 7 – Agent Memory Architectures

## Slide 1

Kỹ thuật lập trình trong trí tuệ nhân tạo

Agent Memory
Architectures
Types, architectures, evaluation, and open challenges of memory for agents

Memory Types

Architectures

Evaluation

Challenges
Đặng Văn Thìn - UIT

## Slide 2

OVERVIEW

Lecture overview
Memory is essential for long-running, multi-session agents.
1 · Motivating Agent Memory

4 · Evaluating Agent Memory

2 · Types of Agent Memory

5 · Challenges & Open Problems

3 · Agent Memory Architectures

Today we introduce the types of agent memory and a few concrete agent memory architectures.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
2

## Slide 3

OVERVIEW

Learning objectives
By the end of this lecture you should be able to:

Recognize importance
Differentiate architectures
Identify challenges

Understand why memory matters in multi-session, user-facing agent systems.
Distinguish agent-memory architectures based on their design patterns.
Recognize the ongoing, open challenges with agent memory.
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
3

## Slide 4

SECTION 1

Motivating Agent Memory

Without memory, agents forget procedures, knowledge, and progress across sessions. Memory fixes that.

## Slide 5

MOTIVATION

Problems without memory

Loss of procedure
Loss of knowledge
Loss of progress

Every time, you need to teach the agent the task again — no reuse of learned skills.
Important facts, rules, and preferences can be lost between sessions.
As sessions grow longer, the agent forgets what it did, earlier goals, earlier instructions.

A stateless agent restarts from zero each session — costly, frustrating, and unreliable for real tasks.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
5

## Slide 6

MOTIVATION

Benefits of agent memory

Personalization
Learning from experience
Statefulness

Agents can learn your personal preferences and tailor behavior over time.
Agents can learn a skill in one session and apply it later.
Continue where you left off — "open up the proposal we were working on again".

Memory turns a one-shot assistant into a persistent, improving collaborator.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
6

## Slide 7

MOTIVATION · EXAMPLE

Personalization
Agents that adapt to a user's evolving preferences across many conversations — remembering tastes, goals and constraints so responses stay relevant over time.
What it needs  semantic memory of the user, kept up to date as preferences change
Why it is hard  preferences evolve; recent ones may contradict older ones
Studied in  preference-tracking benchmarks and memory managers (e.g., Mem0)

Good personalization requires knowing which preferences to keep, update, or drop — not just storing everything.

Example: [Jiang et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
7

## Slide 8

MOTIVATION · EXAMPLE

Learning from experience
Agents that extract reusable procedures from what they have already done — turning past successful trajectories into skills or workflows to reuse later.
What it needs  procedural memory induced from past trajectories
Payoff  later tasks reuse learned workflows instead of starting from scratch
Studied in  Agent Workflow Memory (AWM), which induces workflows from trajectories

Experience-based learning is how agents get better at a task family over time without retraining weights.

Example: [Wang et al., 2024 — AWM]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
8

## Slide 9

MOTIVATION · EXAMPLE

Statefulness
Agents that resume long-horizon work across sessions — picking up an unfinished task with its goals, progress and context intact.
What it needs  episodic memory of prior sessions plus the task state
User experience  "open up the proposal we were working on again" just works
Studied in  long-horizon, cross-session agent evaluations

Statefulness is what makes an agent feel like a continuous collaborator rather than a fresh chatbot each time.

Example: [Du et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
9

## Slide 10

SECTION 2

Types of Agent Memory

A shared vocabulary from CoALA: working, episodic, semantic and procedural memory — parametric vs context.

## Slide 11

MEMORY TYPES

Cognitive Architectures for Language Agents (CoALA)
CoALA provides a shared framework for reasoning about the memory of language agents.
Separates memory from action  working memory (what is in context) vs long-term memory (what is stored)
Three long-term stores  episodic, semantic, and procedural memory
A common language  lets us compare very different concrete architectures on equal footing

We use CoALA's vocabulary throughout this lecture to classify every memory system we see.

Framework: CoALA [Sumers et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
11

## Slide 12

MEMORY TYPES

CoALA: working memory + long-term memory

Long-Term Memory

Working Memory

Episodic
Past trajectories / conversation logs

Typically the context window
Observations & goals
User input
Internal reasoning

Semantic
Facts about the world & the user

Procedural
Rules & skills — how to do tasks

Framework: CoALA [Sumers et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
12

## Slide 13

MEMORY TYPES

Working Memory
Typically the context window — what the agent currently sees and is reasoning over right now.
Contents  observations, goals, user input, and the agent's internal reasoning
Lifespan  transient — exists only for the current step/turn
Limit  bounded by the model's context window size

Working memory is "RAM": fast and in-context, but small and wiped when the window moves on.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
13

## Slide 14

MEMORY TYPES

Episodic Memory
Sequences of the agent's past behaviors (trajectories) — in chatbots, a store of all prior conversations.
Form  typically the raw logs of what occurred, step by step
Use  recall what happened before; replay or learn from past episodes
Example  the full history of a multi-session task or conversation

Episodic memory is the agent's "diary" — the literal record of its experience.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
14

## Slide 15

MEMORY TYPES

Semantic Memory
Stores facts about the world — details about the user, preferences, and general knowledge.
Contents  durable facts: user name, preferences, domain knowledge
Familiar  this is what people typically think of as "chatbot memory"
Form  often distilled facts (not raw logs), retrieved when relevant

Semantic memory answers "what do I know?" — the facts, separated from the episodes that produced them.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
15

## Slide 16

MEMORY TYPES

Procedural Memory
The set of rules that can be applied to working memory to determine the agent's behavior — essentially its skills.
Meaning  the knowledge of HOW to complete tasks
Form  rules, routines, or reusable skills/workflows
Example  a learned procedure for booking a flight or crafting a tool

Procedural memory answers "how do I do this?" — the skills, as opposed to the facts.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
16

## Slide 17

MEMORY TYPES

Parametric vs Context Memory

Parametric

Context

Where  built into the model weights
Semantic  pre-trained knowledge
Procedural  instruction following
Episodic  not applicable
Update  can be fine-tuned to add knowledge/skills
Where  added to the model context
Semantic  retrieved facts
Procedural  retrieved skills
Episodic  retrieved conversations
Update  managed by the context manager to pull memories
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
17

## Slide 18

MEMORY TYPES

Recap — the memory types

Type

What it stores

Example

Working

Current context the agent reasons over

The context window

Episodic

Past trajectories & conversations

Raw conversation logs

Semantic

Facts about the world & the user

User preferences, knowledge

Procedural

Rules & skills — how to do tasks

Agent skills / tool routines

These four types + the parametric/context split give us a vocabulary to compare concrete memory architectures next.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
18

## Slide 19

SECTION 3

Agent Memory Architectures

What, When, How — the memory systems and four recurring design patterns for building agent memory.

## Slide 20

ARCHITECTURES

Key questions: What, When, How?

WHAT to store/retrieve?
WHEN to trigger it?
HOW to store/retrieve?

Facts (specific & general), procedures, conversation progression, …
Agent tools (on-demand), background workers, event-driven, …
Filesystem, databases (retrieval), knowledge graphs, …

Every memory architecture is an answer to these three questions — keep them in mind as we compare systems.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
20

## Slide 21

ARCHITECTURES · HOW

Three systems for memory
Underlying memory needs some way to get/store information to disk — three common approaches.

Filesystem
Database
Knowledge Graph

Every memory is a file; the agent manages its own memories with bash tools.
Vector DB, SQLite, or BM25 to store and retrieve memories.
Entities + relations as a temporal, relational graph.

We look at each system in turn — then at the patterns built on top of them.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
21

## Slide 22

ARCHITECTURES · HOW

Memory system: Filesystem
Every memory is a file, and the agent can manage its own memories directly.
Agent-managed  the agent reads, writes and edits memory files itself
Hierarchy by default  folders organize memories naturally
Memory tools  grep, ls and other bash commands become the memory tools

Simple and transparent: memory is just files the agent navigates — no separate index needed.

Example: LangChain agent-builder memory system
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
22

## Slide 23

ARCHITECTURES · HOW

Memory system: Database
Store memories in a database and retrieve them when relevant — the same tooling as the RAG lecture.
Vector database  build a vector DB and retrieve memories by semantic similarity
SQLite  common when you want to search over structured metadata
BM25  for exact-term lookup of specific identifiers or keywords

Recall our RAG lecture — memory retrieval is RAG over the agent's own history and facts.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
23

## Slide 24

ARCHITECTURES · HOW

Memory system: Knowledge Graph
Represent memories as entities and relations in a graph (e.g., Zep) — temporal and relational.
Entities & relations  "user → works_at → company → in → city"
Temporal  edges carry validity over time, so facts can be superseded
Strength  relational and multi-hop queries that pure vector search struggles with

Knowledge graphs trade heavier setup for richer, relational, time-aware memory.

Knowledge graph example: Zep [Rasmussen et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
24

## Slide 25

ARCHITECTURES

Four design patterns

1 · Learning Procedures from Experience
2 · Tiered Memory Hierarchy

Recall past successful trajectories and reuse them as skills/workflows.
Organize short-term and long-term memory; page information in and out.

3 · Reflective Memory Consolidation
4 · Memory Maintenance

Reflect on memories before storing them, producing higher-level insights.
Clean up, remove, and update old or conflicting memories over time.
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
25

## Slide 26

PATTERN 1

Learning Procedures from Experience

Recall past successful trajectories and store them as reusable skills or workflows.

## Slide 27

PATTERN 1 · LEARNING PROCEDURES

Voyager
An agent that builds a growing library of reusable code skills from its own experience.
Skill library  each learned behavior is stored as a code skill with a description
Self-verification  skills are refined via environment feedback before being kept
Compositional  new skills are built from previously learned ones

Result: Voyager crafted diamond tools in 102 prompt iterations — never achieved without the skill library.

Voyager [Wang et al., 2023]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
27

## Slide 28

PATTERN 1 · LEARNING PROCEDURES

How the Voyager skill library works
Skills accumulate and compose — the library is the agent's procedural memory.

1. Attempt task

2. Verify & refine

3. Store skill

4. Retrieve & reuse

Agent writes code to act in the environment.
Environment feedback fixes the skill until it works.
Save the working code + a description to the library.
Fetch relevant skills by description for new tasks.

The library turns one-off solutions into a durable, reusable skill set — procedural memory that grows.

Voyager [Wang et al., 2023]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
28

## Slide 29

PATTERN 1 · LEARNING PROCEDURES

Agent Workflow Memory (AWM)
Induces reusable "workflows" — common, repeatable action sequences — from past agent trajectories.
Induce workflows  mine recurring sub-routines out of successful trajectories
Generalize  workflows abstract away task-specific details
Reuse  apply known workflows to speed up and stabilize new tasks

AWM is procedural memory for web agents — learned workflows instead of hand-written ones.

AWM [Wang et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
29

## Slide 30

PATTERN 1 · LEARNING PROCEDURES

How AWM uses workflows
The induced workflows are injected into the system prompt as context when solving a task.
Offline mode  induce workflows from a set of training examples beforehand
Online mode  induce from test-time trajectories as the agent works
Effect  improves success rate on long web-agent tasks

Workflows live in the prompt as context — a lightweight way to carry procedural memory into each task.

AWM [Wang et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
30

## Slide 31

PATTERN 1 · LEARNING PROCEDURES

Skill Files
Procedural memory stored as skill files (markdown / code), e.g., Claude Skills.
Readable & editable  skills are plain files a human or agent can inspect and update
Updatable  improve or add skills over time without retraining
Common solution  the go-to approach for generalist, user-facing agents

Skill files make procedural memory explicit, versionable and shareable across agents.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
31

## Slide 32

PATTERN 1 · LEARNING PROCEDURES

A limitation
Procedural memory stores are not robust to dynamic environments.
Brittleness  skills learned in one setting may fail when the world changes
Transfer  procedures do not always generalize to new conditions
Open question  how do we keep learned procedures valid as the environment shifts?

Learning skills is only half the problem — keeping them correct over time is still open.

Limitation [Cao et al., 2026]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
32

## Slide 33

PATTERN 2

Tiered Memory Hierarchy

Give the LLM tools to manage its own memory — paging information between in-context and external tiers.

## Slide 34

PATTERN 2 · TIERED MEMORY

MemGPT
Key insight: give the LLM tools to manage its own memory — like OS virtual-memory paging.

Self-managed memory  the LLM decides what to keep in context
FIFO messages  recent history evicts oldest first
Archival = vector DB  long-term store searched on demand
Recall = history  full conversation log by string/date lookup
Main context (in LLM)

Working context
editable memory

FIFO messages
recent history
External context (out of LLM)

Recall storage
conversation history

Archival storage
vector database
The LLM calls functions to page memory between the tiers.
MemGPT [Packer et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
34

## Slide 35

PATTERN 2 · TIERED MEMORY

MemGPT memory functions
The model edits and searches its memory through a small set of tool calls.

Write / Replace

Search

Working context write  append a new fact to editable memory
Working context replace  overwrite an outdated fact
Archival write  similar tools exist for archival memory
Note  no write to recall memory (it is the raw log)
Recall storage  string / date lookup over conversation history
Archival storage  semantic search over the vector database
Not needed  no search of working memory — it is already in context
MemGPT [Packer et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
35

## Slide 36

PATTERN 2 · TIERED MEMORY

MemoryOS
Organizes memory into short-term, medium-term, and long-term persona tiers — an OS-style hierarchy.
Short-term memory  the current interaction
Medium-term memory  recent, consolidated context
Long-term persona memory  a durable model of the user & preferences

Like MemGPT, MemoryOS pages information between tiers — but with an explicit persona layer for the user.

MemoryOS [Kang et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
36

## Slide 37

PATTERN 3

Reflective Memory Consolidation

Reflect on raw memories before storing them — turning observations into higher-level insights.

## Slide 38

PATTERN 3 · REFLECTIVE CONSOLIDATION

Reflexion
After acting, the agent reflects on outcomes and writes verbal self-feedback into memory.
Reflect on failures  turn an outcome into a natural-language lesson
Store reflections  keep them and feed them into the next attempt
Why it matters  reflecting measurably improves reliability on later tries

Reflexion consolidates raw episodes into actionable lessons — memory as self-improvement.

Reflexion [Shinn et al., 2023]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
38

## Slide 39

PATTERN 3 · REFLECTIVE CONSOLIDATION

Generative Agents
Store raw observations in a memory stream, then periodically reflect to synthesize higher-level insights.
Memory stream  a time-stamped log of observations (episodic memory)
Reflection  periodically summarize observations into abstract insights
Insights feed back  higher-level memories guide future behavior

Reflection builds a hierarchy of memory — from raw observations up to durable insights.

Generative Agents [Park et al., 2023]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
39

## Slide 40

PATTERN 3 · REFLECTIVE CONSOLIDATION

Generative Agents: memory retrieval
When recalling, memories are scored on three dimensions — not relevance alone.

Relevance
Recency
Importance

How related is the memory to the current situation?
How recently was the memory created or accessed?
How significant was the memory at generation time?

score  =  relevance  +  recency  +  importance        # retrieve the top-scoring memories
Generative Agents [Park et al., 2023]  ·  the triad later reused by memory benchmarks
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
40

## Slide 41

PATTERN 4

Memory Maintenance

Clean up, update and resolve conflicts in memory over time — often with background or dedicated agents.

## Slide 42

PATTERN 4 · MEMORY MAINTENANCE

Sleep-Time Compute
Do memory work "offline" between interactions, so query time stays cheap and fast.
Offline processing  organize, summarize and index memories while the agent is idle
Cheaper queries  the heavy lifting is already done when the user asks
Analogy  like consolidating memories during sleep

Moving memory maintenance off the critical path keeps responses fast without sacrificing organization.

Sleep-Time Compute [Lin et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
42

## Slide 43

PATTERN 4 · MEMORY MAINTENANCE

A-Mem: Agentic Memory
Key idea: build an agent JUST for memory management — an autonomous memory controller.
Dedicated memory agent  a separate agent decides how to organize memories
Dynamic structure  links related memories and evolves the structure over time
Autonomy  memory maintenance becomes an agentic process, not a fixed rule

A-Mem treats memory curation itself as an agentic task — the system reorganizes as it learns.

A-Mem [Xu et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
43

## Slide 44

PATTERN 4 · MEMORY MAINTENANCE

Mem0
A background memory workflow detects conflicts and automatically updates memories.

ADD

UPDATE

DELETE

NOOP
store a new memory
refine an existing memory
remove a contradicted memory
do nothing — already consistent

Four memory actions keep memory consistent — resolving conflicts automatically in the background.

Mem0 [Chhikara et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
44

## Slide 45

ARCHITECTURES

Recap — architectures

Pattern

Core idea

Examples

Learning Procedures

Reuse past successful trajectories as skills

Voyager, AWM, Skill Files

Tiered Memory Hierarchy

Page memory between in-context & external tiers

MemGPT, MemoryOS

Reflective Consolidation

Reflect before storing → higher-level insights

Reflexion, Generative Agents

Memory Maintenance

Clean up, update & resolve conflicts over time

Sleep-Time Compute, A-Mem, Mem0

Underneath, every system still needs a store (filesystem, database, or knowledge graph) and answers What / When / How.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
45

## Slide 46

SECTION 4

Evaluating Agent Memory

Good memory evals should be realistic, long-context, challenging and verifiable — and recent benchmarks aim for that.

## Slide 47

EVALUATION

Desiderata for memory benchmarks

Realistic
Long-Context

Both the memory source (the "haystack") and the queries should reflect real scenarios.
No need to benchmark memory on short conversations — the point is long horizons.

Challenging
Verifiable

If the benchmark is too easy it won't distinguish failures between systems.
We should know clearly when the system succeeds or fails at the task.
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
47

## Slide 48

EVALUATION

Four memory benchmarks

LoCoMo
PersonaMem

Multi-task QA over many long simulated conversations with agents role-playing as users.
Personal-preference multiple choice over simulated conversations with evolving preferences.

LongMemEval-v2
MemoryArena

Web-agent trajectory detail recall with diverse, human-written queries over huge haystacks.
Multi-task verifiable completion with progressively building subtasks in real environments.

The benchmarks get progressively more realistic — from simulated chats to real agent trajectories and tasks.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
48

## Slide 49

EVALUATION · BENCHMARK

LoCoMo
Evaluating very long-term conversational memory: multi-task QA over many long simulated conversations.
Setup  agents role-play as users; built on the Generative Agents architecture
Tasks  question answering and other tasks over the conversation history
Key finding  even when models retrieve the right memories, they can't always USE them

LoCoMo exposes a gap: retrieval is necessary but not sufficient — using recalled memory correctly is hard.

LoCoMo [Maharana et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
49

## Slide 50

EVALUATION · BENCHMARK

LoCoMo — properties
Scored against the four desiderata:

Realistic
Simulated conversations between users — not exactly what agents retrieve from.

Partial

Long-Context
~16.6k tokens per conversation.

Partial

Challenging
Multi-task and adversarial.

Yes

Verifiable
Question answering has ground truth.

Yes

Next: we can simulate conversations with an assistant agent instead of between users →

LoCoMo [Maharana et al., 2024]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
50

## Slide 51

EVALUATION · BENCHMARK

PersonaMem
Personal-preference multiple choice over simulated user–agent conversations with evolving preferences.
Setup  user talks to an assistant agent; preferences change over time
Task  multiple-choice questions about the user's current preferences
Key finding  memory/RAG are essential; Mem0 helps with preference evolution & recency

PersonaMem targets the realistic problem that user preferences drift — and recent ones should win.

PersonaMem [Jiang et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
51

## Slide 52

EVALUATION · BENCHMARK

PersonaMem — properties
Scored against the four desiderata:

Realistic
User–agent conversations are better, but multiple choice isn't how agents really use info.

Partial

Long-Context
Up to almost 1M tokens in a conversation.

Yes

Challenging
Multiple choice with distractors.

Partial

Verifiable
Multiple choice has ground truth.

Yes

Next: what if we had memory over agent trajectories rather than just conversations? →

PersonaMem [Jiang et al., 2025]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
52

## Slide 53

EVALUATION · BENCHMARK

LongMemEval-v2
Web-agent trajectory detail recall with diverse, human-written queries over huge haystacks of trajectories.
Construction  rollouts on four WebArena environments with Codex (GPT-5.2 and GPT-5-mini)
Questions  manually curated across 5 categories; only a few trajectories can answer each
Haystack  100–500 distractor trajectories that do not answer the question

Result: here, filesystem-based memory outperforms retrieval — though a stronger model has the advantage.

LongMemEval-v2 [Wu et al., 2026]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
53

## Slide 54

EVALUATION · BENCHMARK

LongMemEval-v2 — properties
Scored against the four desiderata:

Realistic
Agent trajectories are more realistic, but still multiple choice about old observations.

Partial

Long-Context
Hundreds of millions of tokens across trajectories.

Yes

Challenging
Only a few trajectories in a huge haystack hold the answer.

Yes

Verifiable
Multiple choice has ground truth.

Yes

Next: can we test agents on solving realistic / diverse problems rather than multiple choice? →

LongMemEval-v2 [Wu et al., 2026]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
54

## Slide 55

EVALUATION · BENCHMARK

MemoryArena
Multi-task, verifiable completion benchmark with progressively building subtasks in real environments.
Setup  four distinct, realistic environments with real tasks to complete
Subtasks build up  later steps depend on remembering earlier ones
Key finding  memory controllers were the WEAKEST method — lots of headroom remains

Because the task is real and complex, failure cannot be attributed entirely to memory — but there is clear room to improve.

MemoryArena [He et al., 2026]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
55

## Slide 56

EVALUATION · BENCHMARK

MemoryArena — properties
Scored against the four desiderata:

Realistic
Four distinct, realistic evaluation environments.

Yes

Long-Context
Hundreds of thousands of tokens in trajectories.

Yes

Challenging
Solving real tasks with many building constraints.

Yes

Verifiable
The constraints on the solutions are verifiable.

Yes

MemoryArena satisfies all four desiderata — the most realistic & demanding of the set.

MemoryArena [He et al., 2026]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
56

## Slide 57

EVALUATION

How the benchmarks compare

Benchmark

Realistic

Long-Context

Challenging

Verifiable

LoCoMo

Partial

Partial

Yes

Yes

PersonaMem

Partial

Yes (~1M tok)

Partial

Yes

LongMemEval-v2

Partial

Yes

Yes

Yes

MemoryArena

Yes

Yes

Yes

Yes

Key finding across the board: even when models retrieve the right memories they can't always USE them — lots of headroom remains.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
57

## Slide 58

EVALUATION

Recap — evaluation
What makes a good agent-memory benchmark, and where the field stands.
Good evals are  realistic, long-context, challenging and verifiable
Popular examples  LoCoMo, PersonaMem, LongMemEval-v2 and MemoryArena — progressively more realistic
Recurring lesson  retrieving a memory is not the same as using it well
Headroom  on the hardest, most realistic tasks, current memory methods are still weak

Evaluation is improving fast — but agent memory is far from solved on realistic, verifiable tasks.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
58

## Slide 59

SECTION 5

Challenges & Open Problems

What to remember, how to keep it private and trustworthy, and how to use it correctly — all still open.

## Slide 60

CHALLENGES

Challenges & open problems

What to remember / forget
Trust, Privacy & Control
Using memory correctly

Future relevance is unknown when a memory is created.
Memory is an attack vector, with important privacy implications.
Many cases of over-personalization due to misused memories.

Memory makes agents powerful — but what, when and how to remember, safely and correctly, is an active frontier.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
60

## Slide 61

CHALLENGES

Choosing what to remember & forget
Future relevance is unknown when a memory is created — so neither keeping everything nor forgetting is safe.
Keeping everything  increases retrieval, context, and maintenance costs
Forgetting  can remove useful evidence or unresolved commitments
Even the "unit" is unclear  memory or joke? which aspect of an interaction should be remembered?

There is no universal rule for what to store — the right choice depends on a future we cannot see.

Challenge [Ma et al., 2026]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
61

## Slide 62

CHALLENGES

Trust, Privacy & User Control
Memory is an attack vector, and agents may expose private information they do not know to protect.
Poisoned memory  tampered procedural memories can trigger dangerous behavior [Chen et al., 2024]
Privacy leakage  agents act without fully understanding what you wish to keep private [Shao et al., 2025]
User control  users need visibility into, and control over, what is remembered

Persistent memory raises real security and privacy stakes — stored memories can be exploited or over-shared.

Chen et al., 2024  ·  Shao et al., 2025
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
62

## Slide 63

CHALLENGES

Using memory correctly
LLMs are sometimes over-eager to use what is in their context, leading to over-personalization.
Over-use  models apply memories even when they are not relevant to the task
Partial fixes  better retrieval, or training LLMs to ignore unimportant context — neither fully solved
Individual taste  some users like personalization more than others

Having the right memory is not enough — the agent must also judge WHEN to use it.

Challenge [Hu et al., 2026]
CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
63

## Slide 64

SUMMARY

Summary
What we covered today.
Motivating Agent Memory

Evaluating Agent Memory
Problems without memory; benefits of having it

Desiderata & four benchmarks
Types of Agent Memory

Challenges & Open Problems
Working, episodic, semantic, procedural (CoALA)

What to remember, privacy, correct use
Agent Memory Architectures

Systems + four design patterns

Takeaway: match the memory architecture to the task — and remember that retrieving a memory is not the same as using it well.

CS329Z: Engineering AI Agents  ·  Agent Memory Architectures
64

## Slide 65

CS329Z · ENGINEERING AI AGENTS

See you Monday for
Multi-Agent Systems!

Questions & discussion
Agent Memory Architectures  ·  Diyi Yang, Michael Ryan, John Yang
