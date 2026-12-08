# Project Requirements — Speediance AI Content Creator

> **Disclaimer:** This project is an independent educational prototype created for Project 2. It is not affiliated with, sponsored by, or endorsed by Speediance. All brand and product details are summarized from publicly available sources for educational demonstration only.

---

## 1. Project Summary

- **Project Name:** Speediance AI Content Creator — Context-Aware Fitness Content Prototype
- **Team Members:** Bhabishwor Rana
- **Problem We Are Solving:** Generic AI tools produce repetitive, cliché fitness copy ("AI-Slop") that ignores specific hardware capabilities, misses busy customer pain points, impersonates official brand voices, or risks making unsupported health and weight-loss claims.
- **Target User / Client:** Marketing and content creators building educational and promotional copy for connected home-fitness equipment aimed at **Time-Starved Professionals (ages 30–48)** and **Subscription-Averse Tech Lifters (ages 28–45)** evaluating high-ticket home strength training.
- **Success Criteria:**
  1. System ingests and separates Markdown files from both a **Primary Knowledge Base** (verified Speediance Gym Monster 2 specs, ICPs, and governance rules) and a **Secondary Research Layer** (customer pain points, commercial-gym & competitor comparisons, and behavioral motivation levers).
  2. System generates brand-aligned, compliant content across three formats (`Social Post`, `Customer Email`, `Blog Outline`) using reusable prompt templates and an LLM API.
  3. Controlled side-by-side comparisons (including equal-context v2 benchmarks against Gemini Hydrogen 4) prove outputs enforce stricter brand governance, format discipline, and claim safety than zero-shot prompting.
  4. Automated unit tests (`pytest`) verify Markdown cleaning and dual knowledge-base loading, and project progression is documented across three Trello Kanban checkpoints (`planning`, `midpoint`, `final`).

---

## 2. Scope

### Must Have
- [x] **Dual Knowledge Bases:** Separate `knowledge_base/primary/` (`brand_and_products.md`, `target_audience.md`, `content_rules.md`) and `knowledge_base/secondary/` (`customer_pain_points.md`, `competitor_analysis.md`, `home_fitness_trends.md`) upgraded with verified Gym Monster 2 specs, ICPs, and behavioral research.
- [x] **Markdown Ingestion:** Python parser (`src/document_processor.py` & `src/knowledge_base.py`) that reads, cleans, and structures both knowledge bases separately.
- [x] **LLM API Integration:** Secure API connection (`src/llm_integration.py`) using environment variables (`.env` excluded from Git) with error handling.
- [x] **Reusable Prompt Templates:** 3 distinct format templates plus a revision builder (`src/prompt_templates.py`) implementing Contextual Placement, Style Variation, active voice, zero modal hedging, anti-tricolon rules, and claim-safety guardrails.
- [x] **CLI Content Pipeline:** End-to-end `Document → Generate → Human Review/Iterate ([A]/[R]/[Q]) → Save` workflow (`src/content_pipeline.py` & `src/main.py`).
- [x] **Uniqueness & Governance Evidence:** Side-by-side comparisons (`examples/comparison.md`) contrasting our system's outputs against generic zero-shot baselines across Social Posts, Customer Emails, and Blog Outlines.
- [x] **Specs, Agent Config & Kanban:** Root `PROJECT_REQUIREMENTS.md`, `config/vscode_agent.json`, `README.md`, and 3 Trello full-board screenshots.

### Should Have
- [ ] **Automated Content Brief Step:** Intermediate `Brief` stage generating a 5-bullet structured content brief before drafting the final asset.
- [x] **Unit Tests:** `pytest` coverage (`tests/__init__.py` & `tests/test_kb.py`) verifying Markdown cleaning, UTF-8 reading, and dual knowledge-base initialization (`3 passed`).
- [x] **Timestamped Output Archive:** Automatic Markdown export of approved drafts into an `outputs/` directory.

### Could Have
- [ ] **Multi-Format Export:** Exporting drafts into JSON or HTML newsletter templates.
- [ ] **Vector Store / Full RAG:** Embedding-based semantic retrieval over a larger research corpus *(explicitly optional per Project 2 brief; deferred until file-based context works end-to-end)*.

### Out of Scope
- Official Speediance software, internal company data, or commercial deployment.
- Full web application, user authentication, or mobile app.
- Automated publishing directly to LinkedIn, Instagram, or email platforms.
- Personalized workout prescriptions, injury diagnosis, or medical/nutritional advice.

---

## 3. Functional Requirements (FR)

| ID | Requirement | Acceptance Criteria | Trello Card |
| :--- | :--- | :--- | :--- |
| **FR-001** | **Primary Knowledge Base Setup:** Maintain company-specific Speediance Gym Monster 2 Markdown files (`brand_and_products.md`, `target_audience.md`, `content_rules.md`). | Given `knowledge_base/primary/`, each file contains verified Gym Monster 2 specs (`0.25 m²`, `40–60 dB`, `100 kg`, `0.5 kg` increments, `Smart Spotter`, zero mandatory subscription), buyer ICPs, and strict safety/style rules. | `FR-001: Primary Speediance KB` |
| **FR-002** | **Secondary Research Layer Setup:** Maintain industry-context Markdown files (`home_fitness_trends.md`, `customer_pain_points.md`, `competitor_analysis.md`). | Given `knowledge_base/secondary/`, each file documents customer barriers (commute, renter restrictions, solo-lifting anxiety, subscription fatigue), commercial-gym & competitor comparisons, and behavioral motivation levers. | `FR-002: Secondary Fitness KB` |
| **FR-003** | **Markdown Document Ingestion:** Parse and load Markdown documents separately by knowledge base layer. | Given valid `.md` files in `primary/` and `secondary/`, when `load_markdown_file` and `KnowledgeBaseManager` run (verified by `tests/test_kb.py`), cleaned text blocks are returned separately and missing-file errors are handled gracefully. | `FR-003: Markdown Loader` |
| **FR-004** | **LLM API Integration:** Connect to an LLM provider via environment variables to generate text completions. | Given a valid API key in `.env`, when `generate_content()` is called with system and user prompts, a non-empty string response is returned; if the key is missing or the API fails, a clear error message is raised without exposing secrets. | `FR-004: LLM Client` |
| **FR-005** | **Reusable Prompt Engineering Templates:** Provide reusable prompt builders for `Social Post`, `Customer Email`, `Blog Outline`, and `[R]` revision. | Given primary context, secondary context, and a user topic, each template enforces active voice, zero `can/could/may/might` hedging, zero tricolons, free-vs.-optional transparency, honest caveats, and a non-affiliation disclaimer. | `FR-005: Prompt Templates` |
| **FR-006** | **CLI Pipeline & Human-in-the-Loop Review:** Execute the end-to-end generation workflow with human approval or feedback iteration. | Given a selected template and topic in `main.py`, the system generates a draft, displays it for review, supports `[R]` feedback-driven revision, and saves approved Markdown to `outputs/`. | `FR-006: CLI Pipeline` |
| **FR-007** | **Uniqueness & Differentiation Evidence:** Compare system output against generic baselines on identical topics. | Given identical topic inputs (and structured, role-based equal-context prompts v3 tests against Gemini Hydrogen 4), `examples/comparison.md` documents exact sentence-level differences across governance, format discipline, spec precision, and style compliance. | `FR-007: Uniqueness Comparison` |
| **FR-008** | **Documentation & VSCode Agent Configuration:** Document setup instructions, non-affiliation disclaimers, unit tests, and AI coding-agent configuration. | Repository includes a complete `README.md`, `.env.example`, `.gitignore`, `tests/test_kb.py`, and `config/vscode_agent.json`. | `FR-008: Docs & Agent Config` |

---

## 4. Non-Functional Requirements

- **Reliability:** API calls and file reads must use `try/except` blocks so malformed Markdown files or transient API timeouts produce readable CLI diagnostics instead of unhandled tracebacks.
- **Privacy & API-Key Handling:** All API keys must be loaded exclusively from `.env` via `python-dotenv`. `.env` must remain listed in `.gitignore` and never appear in Git commit history. No personal or proprietary Speediance data is stored.
- **Maintainability:** Codebase must separate concerns across dedicated modules (`document_processor.py`, `knowledge_base.py`, `prompt_templates.py`, `llm_integration.py`, `content_pipeline.py`, `main.py`) with type hints, docstrings, and automated `pytest` checks.
- **Content Safety & Ethics:** Generated content must never promise guaranteed weight loss, muscle gain, or injury prevention, must transparently distinguish free features from optional add-ons (`Wellness+`, `Speediance Care`), and must carry the educational prototype disclaimer.

---

## 5. Kanban / Project Management

- **Board Name:** AC PT OCT 2026 `Project 2 - Speediance AI content creator`
- **Board Link:** `https://trello.com/invite/b/6b11a3c9606b1b627edf2c6c/ATTIe7c91d4b0d31db1325d308c4c7ba6edeE5ECCC30/project-2-speediance-ai-content-creator`
- **Workflow Columns:** `Backlog(to do)` → `Doing (WIP: 2)` → `Review` → `Done`
- **WIP Limit:** Maximum **2 cards** in `Doing` at any time to enforce small-batch execution.
- **Definition of Done (Pinned on `Done` list):**
  1. Code or Markdown deliverable is saved in the proper repository directory.
  2. Functionality is tested locally with no unhandled errors (including `pytest -v`).
  3. Any AI-assisted code has been manually reviewed and verified by a human.
  4. Changes are committed to Git with a clear commit message and linked to an `FR-xxx` ID.
- **Review Cadence & Checkpoints:**
  - `p2-kanban-planning.png` — Captured immediately after initial Backlog setup.
  - `p2-kanban-midpoint.png` — Captured after core pipeline (`FR-001`–`FR-006`) completion.
  - `p2-kanban-final.png` — Captured once comparisons, unit tests, and documentation (`FR-007`–`FR-008`) are in `Done`.

---

## 6. AI Coding-Agent Rules

- **AI Coding Agent(s) Used:** VSCode Agent / GitHub Copilot (configured in `config/vscode_agent.json`).
- **What the Agent Is Allowed to Do:**
  - Scaffold boilerplate Python modules, type hints, docstrings, and `try/except` error-handling blocks.
  - Assist with Markdown parsing utilities, CLI input/output formatting, and `pytest` test cases.
  - Suggest prompt template refinements and knowledge-base structuring.
- **What the Agent Is Not Allowed to Do:**
  - Read, print, hardcode, or commit `.env` files or API keys.
  - Fabricate unverified Speediance technical specifications or medical claims.
  - Introduce unapproved heavy dependencies (e.g., vector databases or full RAG frameworks) outside MVP scope.
- **How Humans Review AI-Generated Code:**
  - Every generated function is read line-by-line before saving, tested locally against sample Markdown files and `pytest`, and audited against prompt-rule compliance.
- **How We Protect Secrets & Private Data:**
  - `.env` is excluded via `.gitignore` and agent workspace rules; only `.env.example` with placeholder keys is tracked in Git.

---

## 7. Prompt Tracking Log

| # | Development Task | Prompt Used with Coding Assistant | Manual Verification & Adjustments Made |
| :--- | :--- | :--- | :--- |
| **1** | **Core Ingestion & LLM Client (`Step 3`)** | *"Build `src/document_processor.py` to strip HTML from parsed Markdown cleanly, `src/knowledge_base.py` to load primary and secondary folders with `=== SOURCE: ===` headers, and `src/llm_integration.py` using `python-dotenv` and `gpt-4o-mini` with error handling."* | Verified UTF-8 reading and whitespace collapsing; updated `.env` after catching a `401 AuthenticationError` from the placeholder key and confirmed `API OK` via `python -m src.llm_integration`. |
| **2** | **Prompt Templates & CLI Loop (`Step 4`)** | *"Create `src/prompt_templates.py` with a reusable system prompt enforcing `content_rules.md` plus templates for Social Post, Customer Email, and Blog Outline, and wire a `[A]pprove / [R]evise / [Q]uit` CLI in `src/main.py`."* | Tested end-to-end with `python -m src.main`; verified human revision loop (`[R]`) passes reviewer feedback back to the LLM and saves approved Markdown files into `outputs/`. |
| **3** | **Iterative Prompt Refinement (`Step 5`)** | *"Compare generic ChatGPT output vs. our Speediance CLI output on staying consistent with strength training at home for busy professionals, and tighten `BASE_SYSTEM_PROMPT` to remove generic LinkedIn hook clichés."* | Reviewed side-by-side output in `examples/comparison.md`; added explicit negative constraints banning rhetorical hook clichés and hashtags/emojis. |
| **4** | **Eliminate AI Stylistic Tells (`Step 5b`, 2026-12-05)** | *"Update `BASE_SYSTEM_PROMPT` and all 3 template builders in `src/prompt_templates.py` to ban three-part phrasing, filler transitions, modal hedging (`can/could/may`), generic closings, and passive voice."* | Replaced earlier `"can support / may help"` hedging with direct active-voice facts; caught missing email greetings/sign-offs during testing and updated `customer_email_template()` to require them explicitly. |
| **5** | **Unit Testing (`Step 6`, 2026-12-07)** | *"Add `tests/__init__.py` and `tests/test_kb.py` to verify Markdown HTML/whitespace cleaning, UTF-8 file loading, and `KnowledgeBaseManager` initialization."* | Resolved initial import and signature mismatches against `load_markdown_file` (returns `dict`) and `KnowledgeBaseManager`; confirmed `3 passed in 0.08s` via `pytest -v`. |
| **6** | **Full KB Upgrade & Equal-Context Benchmarks (`Step 7`, 2026-12-07)** | *"Upgrade all 6 files in `knowledge_base/primary/` and `knowledge_base/secondary/` from the comprehensive Gym Monster 2 marketing plan, align `src/prompt_templates.py`, and benchmark Social Post, Customer Email, and Blog Outline against Gemini Hydrogen 4 under equal context, role based Prompt."* | Verified concrete spec grounding (`0.25 m²`, `40–60 dB`, `0.5 kg`, `Smart Spotter`, zero mandatory subscription), transparent free-vs.-optional framing, and documented residual multi-turn `[R]` drift in `examples/comparison.md`. |

---

## 8. Change Log

| Date | Requirement / Decision Changed | Why It Changed |
| :--- | :--- | :--- |
| 2026-12-03 | Confirmed vector databases, embeddings, and full RAG as `Out of Scope` / `Could Have` stretch only. | Project 2 brief specifies Markdown ingestion and prompt context as the MVP baseline; avoiding RAG prevents blocking the MVP core build. |
| 2026-12-03 | Scoped MVP to 3 prompt templates (`Social Post`, `Customer Email`, `Blog Outline`) and 1 target persona (busy professionals). | Focusing on a well-defined audience produces sharper uniqueness differentiation against generic ChatGPT than broad fitness messaging. |
| 2026-12-05 | Added strict anti-AI-slop style rules (`active voice`, zero `can/could/may/might`, no tricolons, no filler openers) and explicit email greeting/sign-off requirements. | Instructor review identified subtle AI phrasing tells, and live CLI email testing showed salutations were skipped unless explicitly required. |
| 2026-12-07 | Upgraded all 6 `primary/` and `secondary/` knowledge base files to full Gym Monster 2 marketing plan depth, expanded to 2 primary ICPs, added `tests/test_kb.py`, and standardized comparisons in `examples/comparison.md`. | Moving beyond the 2-hour MVP enabled  equal-context, role-based prompt benchmarking against Gemini Hydrogen 4 and automated `pytest` verification of the core ingestion layer. |
| 2026-12-08 | Changed Log & Prompt Tracking Log | added one brief entry recording my brand-voice pivot (removing output disclaimers so drafts are publish-ready for Speediance's marketing team) and the addition of tests/test_prompts.py. | 