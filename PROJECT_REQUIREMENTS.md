# Project Requirements — Speediance AI Content Creator

> **Disclaimer:** This project is an independent educational prototype created for Project 2. It is not affiliated with, sponsored by, or endorsed by Speediance. All brand and product details are summarized from publicly available sources for educational demonstration only.

---

## 1. Project Summary

- **Project Name:** Speediance AI Content Creator — Context-Aware Fitness Content Prototype
- **Team Members:** Bhabishwor Rana 
- **Problem We Are Solving:** Generic AI tools produce repetitive, cliché fitness copy ("AI-Slop") that ignores specific hardware capabilities, misses busy customer pain points, and risks making unsupported health or weight-loss claims.
- **Target User / Client:** Marketing and content creators building educational and promotional copy for connected home-fitness equipment aimed at **busy professionals (ages 25–45)** who want space-saving strength training at home.
- **Success Criteria:**
  1. System ingests and separates Markdown files from both a **Primary Knowledge Base** (Speediance-specific context & safety rules) and a **Secondary Research Layer** (home-fitness trends, competitor positioning, and customer pain points).
  2. System generates brand-aligned, compliant content across multiple formats using reusable prompt templates and an LLM API.
  3. Side-by-side comparison proves outputs are demonstrably more specific, on-brand, and compliant than generic ChatGPT outputs on the same topic.
  4. Project progression is documented across three Trello Kanban checkpoints (`planning`, `midpoint`, `final`) and maintained in this specification file.

---

## 2. Scope

### Must Have
- [x] **Dual Knowledge Bases:** Separate `knowledge_base/primary/` (brand, product specs, audience, safety rules) and `knowledge_base/secondary/` (market trends, pain points, competitor analysis) Markdown files with cited public sources.
- [x] **Markdown Ingestion:** Python parser (`document_processor.py` & `knowledge_base.py`) that reads, cleans, and structures both knowledge bases.
- [x] **LLM API Integration:** Secure API connection (`llm_integration.py`) using environment variables (`.env` excluded from Git) with error handling.
- [x] **Reusable Prompt Templates:** At least 3 distinct templates (`prompt_templates.py`) implementing Contextual Placement, Style Variation, and strict claim-safety guardrails.
- [x] **CLI Content Pipeline:** End-to-end `Document → Generate → Human Review/Iterate → Save` workflow (`content_pipeline.py` & `main.py`).
- [x] **Uniqueness Evidence:** Side-by-side comparison (`examples/uniqueness_comparison.md`) contrasting our system's output against generic ChatGPT.
- [x] **Specs, Agent Config & Kanban:** Root `PROJECT_REQUIREMENTS.md`, `config/vscode_agent.json`, `README.md`, and 3 Trello full-board screenshots.

### Should Have 
- [ ] **Automated Content Brief Step:** Intermediate `Brief` stage generating a 5-bullet structured content brief before drafting the final asset.
- [x] **Unit Tests:** Basic `pytest` coverage for Markdown parsing and knowledge base separation.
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

## 3. Functional Requirements

| ID | Requirement | Acceptance Criteria | Trello Card |
| :--- | :--- | :--- | :--- |
| **FR-001** | **Primary Knowledge Base Setup:** Maintain company-specific Speediance Markdown files (`brand_and_products.md`, `target_audience.md`, `content_rules.md`). | Given the `knowledge_base/primary/` directory, each file contains summarized public facts with source URLs/dates, target persona details, and explicit no-medical-claim rules. | `FR-001: Primary Speediance KB` |
| **FR-002** | **Secondary Research Layer Setup:** Maintain industry-context Markdown files (`home_fitness_trends.md`, `customer_pain_points.md`, `competitor_analysis.md`). | Given the `knowledge_base/secondary/` directory, each file documents home-gym market context, customer barriers (space, time, consistency), and competitor comparisons. | `FR-002: Secondary Fitness KB` |
| **FR-003** | **Markdown Document Ingestion:** Parse and load Markdown documents separately by knowledge base layer. | Given valid `.md` files in `primary/` and `secondary/`, when `KnowledgeBaseManager` runs, then cleaned text blocks are returned separately with clear source headers and missing-folder errors are handled gracefully. | `FR-003: Markdown Loader` |
| **FR-004** | **LLM API Integration:** Connect to an LLM provider via environment variables to generate text completions. | Given a valid API key in `.env`, when `generate_content()` is called with system and user prompts, then a non-empty string response is returned; if the key is missing or the API fails, a clear error message is raised without exposing secrets. | `FR-004: LLM Client` |
| **FR-005** | **Reusable Prompt Engineering Templates:** Provide reusable prompt builders for at least 3 content formats (`Social Post`, `Customer Email`, `Blog Outline`). | Given primary context, secondary context, and a user topic, when a template function is called, then it returns a structured prompt enforcing Speediance voice, industry relevance, and negative constraints against AI clichés and guaranteed physical outcomes. | `FR-005: Prompt Templates` |
| **FR-006** | **CLI Pipeline & Human-in-the-Loop Review:** Execute the end-to-end generation workflow with human approval or feedback iteration. | Given a selected template and topic in `main.py`, when the user runs the CLI, then the system generates a draft, displays it for review, allows one feedback-driven revision pass, and saves the approved output to `outputs/`. | `FR-006: CLI Pipeline` |
| **FR-007** | **Uniqueness & Differentiation Evidence:** Compare system output against generic ChatGPT output on the exact same topic. | Given identical topic inputs, `examples/uniqueness_comparison.md` documents both outputs side-by-side and highlights concrete differences in product specificity, audience alignment, and claim safety. | `FR-007: Uniqueness Comparison` |
| **FR-008** | **Documentation & VSCode Agent Configuration:** Document setup instructions, non-affiliation disclaimers, and AI coding-agent configuration. | Repository includes a complete `README.md`, `.env.example`, `.gitignore`, and `config/vscode_agent.json` explaining how the VSCode agent is configured and governed | `FR-008: Docs & Agent Config` |

---

## 4. Non-Functional Requirements

- **Reliability:** API calls and file reads must use `try/except` blocks so malformed Markdown files or transient API timeouts produce readable CLI diagnostics instead of unhandled tracebacks.
- **Privacy & API-Key Handling:** All API keys must be loaded exclusively from `.env` via `python-dotenv`. `.env` must remain listed in `.gitignore` and never appear in Git commit history. No personal or proprietary Speediance data is stored.
- **Maintainability:** Codebase must separate concerns across dedicated modules (`document_processor.py`, `knowledge_base.py`, `prompt_templates.py`, `llm_integration.py`, `content_pipeline.py`, `main.py`) with type hints and docstrings.
- **Content Safety & Ethics:** Generated content must never promise guaranteed weight loss, muscle gain, or injury prevention, and must carry the educational prototype disclaimer.

---

## 5. Kanban / Project Management

- **Board Name:** AC PT OCT 2026 `Project 2 - Speediance AI content creator`
- **Board Link:** `https://trello.com/invite/b/6b11a3c9606b1b627edf2c6c/ATTIe7c91d4b0d31db1325d308c4c7ba6edeE5ECCC30/project-2-speediance-ai-content-creator`
- **Workflow Columns:** `Backlog(to do)` → `Doing (WIP: 2)` → `Review` → `Done`
- **WIP Limit:** Maximum **2 cards** in `In Progress` at any time to enforce small-batch execution.
- **Definition of Done (Pinned on `Done` list):**
  1. Code or Markdown deliverable is saved in the proper repository directory.
  2. Functionality is tested locally with no unhandled errors.
  3. Any AI-assisted code has been manually reviewed and verified by a human.
  4. Changes are committed to Git with a clear commit message and linked to an `FR-xxx` ID.
- **Review Cadence & Checkpoints:**
  - `p2-kanban-planning.png` — Captured immediately after initial Backlog setup.
  - `p2-kanban-midpoint.png` — Captured after core pipeline (`FR-001`–`FR-006`) completion.
  - `p2-kanban-final.png` — Captured once uniqueness comparison and documentation (`FR-007`–`FR-008`) are in `Done`.

---

## 6. AI Coding-Agent Rules

- **AI Coding Agent(s) Used:** VSCode Agent / GitHub Copilot (configured in `config/vscode_agent.json`).
- **What the Agent Is Allowed to Do:**
  - Scaffold boilerplate Python modules, type hints, docstrings, and `try/except` error-handling blocks.
  - Assist with Markdown parsing utilities and CLI input/output formatting.
  - Suggest prompt template refinements and unit test cases.
- **What the Agent Is Not Allowed to Do:**
  - Read, print, hardcode, or commit `.env` files or API keys.
  - Fabricate unverified Speediance technical specifications or medical claims.
  - Introduce unapproved heavy dependencies (e.g., vector databases or full RAG frameworks) outside MVP scope.
- **How Humans Review AI-Generated Code:**
  - Every generated function is read line-by-line before saving, tested locally against sample Markdown files, and adjusted to match project naming and modular structure.
- **How We Protect Secrets & Private Data:**
  - `.env` is excluded via `.gitignore` and agent workspace rules; only `.env.example` with placeholder keys is tracked in Git.

---

## 7. Prompt Tracking Log

| # | Development Task | Prompt Used with Coding Assistant | Manual Verification & Adjustments Made |
| :--- | :--- | :--- | :--- |
| **1** | **Core Ingestion & LLM Client (`Step 3`)** | *"Build `src/document_processor.py` to strip HTML from parsed Markdown cleanly, `src/knowledge_base.py` to load primary and secondary folders with `=== SOURCE: ===` headers, and `src/llm_integration.py` using `python-dotenv` and `gpt-4o-mini` with error handling."* | Verified UTF-8 reading and whitespace collapsing; updated `.env` after catching a `401 AuthenticationError` from the placeholder key and confirmed `API OK` via `python -m src.llm_integration`. |
| **2** | **Prompt Templates & CLI Loop (`Step 4`)** | *"Create `src/prompt_templates.py` with a reusable system prompt enforcing `content_rules.md` plus templates for Social Post, Customer Email, and Blog Outline, and wire a `[A]pprove / [R]evise / [Q]uit` CLI in `src/main.py`."* | Tested end-to-end with `python -m src.main`; verified human revision loop (`[R]`) passes reviewer feedback back to the LLM and saves approved Markdown files into `outputs/`. |
| **3** | **Iterative Prompt Refinement (`Step 5`)** | *"Compare generic ChatGPT output vs. our Speediance CLI output on staying consistent with strength training at home for busy professionals, and tighten `BASE_SYSTEM_PROMPT` to remove generic LinkedIn hook clichés."* | Reviewed side-by-side output in `examples/uniqueness_comparison.md`; added explicit negative constraints banning rhetorical hook clichés and capping hashtags at 3. |
| **4** | **2026-12-05** | **Instructor Review + VSCode Agent** | **Eliminate AI Stylistic Tells (`Step 5b`)** | *"Updated `BASE_SYSTEM_PROMPT` and all 3 template builders in `src/prompt_templates.py` to ban three-part phrasing, filler transitions, modal hedging (`can/could/may`), generic closings, and passive voice."* | **Yes** | Replaced earlier `"can support / may help"` hedging with direct active-voice product facts while keeping no-medical-claim rules intact; re-ran CLI and verified zero `can/could/may` or tricolon patterns in `examples/`. |


---


## 8. Change Log

| Date | Requirement / Decision Changed | Why It Changed |
| :--- | :--- | :--- |
| 2026-12-03 | Confirmed vector databases, embeddings, and full RAG as `Out of Scope` / `Could Have` stretch only. | Project 2 brief specifies Markdown ingestion and prompt context as the MVP baseline; avoiding RAG prevents blocking the MVP core build. | 
| 2026-12-03 | Scoped MVP to 3 prompt templates (`Social Post`, `Customer Email`, `Blog Outline`) and 1 target persona (busy professionals). | Focusing on one well-defined audience produces sharper uniqueness differentiation against generic ChatGPT than broad fitness messaging. | 