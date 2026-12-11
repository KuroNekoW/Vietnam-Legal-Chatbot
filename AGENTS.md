# Agent Instructions (Vietnam-Legal-Chatbot)

Before executing **any** task in this repository, you MUST read and strictly follow:

1. **[docs/AGENT_RULES.md](docs/AGENT_RULES.md)** — Mandatory workflow, architectural rules, testing requirements, and post-task documentation updates.
2. **[docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md)** — Current state of the project, completed features, known issues/pending work, and changelog.
3. **[docs/IMPROVEMENT_TODO.md](docs/IMPROVEMENT_TODO.md)** — Prioritized backlog (`P0`–`P3`) aligned with course slides and codebase audit.

## Mandatory Loop for Every Request
1. **Before starting:** Read `docs/AGENT_RULES.md` and `docs/PROJECT_STATUS.md`.
2. **During execution:** Follow the layered architecture (`Frontend -> API -> LegalRAGPipeline -> Retrieval/Context/Generation -> Models/Storage`) and centralize config in `src/vn_legal_rag/config.py`.
3. **After finishing (if any files or project state changed):** Update `docs/PROJECT_STATUS.md` (status + dated changelog entry) and check off completed items in `docs/IMPROVEMENT_TODO.md` if applicable.
