# Speediance AI Content Creator

A Python command-line content pipeline powered by the OpenAI API (`gpt-4o-mini`) that drafts brand-aligned, proof-driven fitness content—**Social Posts**, **Customer Emails**, and **Blog Outlines**—using structured local Markdown knowledge bases instead of generic structured, role-based equal-context prompts.

> **Disclaimer:** This project is an independent educational prototype created for learning and portfolio demonstration using Speediance Gym Monster 2 as a case study. It is **not** affiliated with, sponsored by, or endorsed by Speediance.

---

## Why Speediance Gym Monster 2?

Connected home strength training is an ideal stress test for domain-grounded AI content generation:

- **Concrete Hardware & Lifestyle Nuance:** The Speediance Gym Monster 2 combines dual 800W direct-drive motors (up to `100 kg` digital resistance in `0.5 kg` increments), a freestanding `0.25 m²` folded footprint, `40–60 dB` acoustics, `Smart Spotter` safety, `Bluetooth Ring 3.0`, and zero mandatory monthly subscriptions. Generic zero-shot prompts routinely miss these specifics, hallucinate features, or default to brand-impersonating ad copy.
- **High-Stakes Guardrails:** Fitness marketing frequently drifts into exaggerated transformations, medical advice, or repetitive AI clichés. Grounding generation in explicit governance rules tests how reliably an LLM pipeline enforces active voice, honest limitations, free-vs.-optional transparency, and non-affiliation boundaries.

---

## How the Pipeline Works

1. **Dual Knowledge Base Ingestion (`src/document_processor.py`, `src/knowledge_base.py`):**
   - **Primary Knowledge Base (`knowledge_base/primary/`):** Verified Gym Monster 2 specifications, real buyer ICPs (Time-Starved Professionals and Subscription-Averse Tech Lifters), and strict content governance rules.
   - **Secondary Research Layer (`knowledge_base/secondary/`):** Real customer pain points, head-to-head comparisons against traditional commercial gyms and competitors (Tonal 2, OxeFit XS1, traditional racks), and behavioral motivation levers (activation energy, decision fatigue, instant PR/wattage feedback).
2. **Template-Driven Style & Safety Enforcement (`src/prompt_templates.py`):**
   - Combines a centralized `BASE_SYSTEM_PROMPT` with dedicated builders for **Social Posts**, **Customer Emails**, and **Blog Outlines**.
   - Enforces active voice, zero modal hedging (`can`/`could`/`may`/`might`), no three-part lists (tricolons), zero filler openers, no AI-slop clichés, transparent separation of free lifetime features vs. optional upgrades (`Wellness+`, `Speediance Care`), and a mandatory non-affiliation disclaimer.
3. **Human-in-the-Loop CLI Review (`src/content_pipeline.py`, `src/main.py`):**
   - Displays every generated draft in the terminal and requires explicit human action: **`[A]` Approve & Save**, **`[R]` Revise with feedback**, or **`[Q]` Quit**. Approved drafts export cleanly to `outputs/`.
4. **Controlled Benchmarking (`examples/comparison.md`):**
   - Evaluates pipeline outputs side-by-side against generic structured, role-based equal-context prompts baselines (including equal-context v3 tests across Social Posts, Customer Emails, and Blog Outlines) with exact sentence-level proofs and candid audits of multi-turn prompt drift.

---

## Folder Structure

```text
P2-speediance-content-creator/
├── config/
│   └── vscode_agent.json            # Safety rules and coding guidelines for AI assistants
├── examples/
│   └── comparison.md                # Side-by-side generic vs. Speediance benchmarks & audits
├── knowledge_base/
│   ├── primary/
│   │   ├── brand_and_products.md    # Verified Gym Monster 2 specs, USPs & safety suite
│   │   ├── target_audience.md       # Buyer ICPs, decision window & search intent
│   │   └── content_rules.md         # Brand safety, accuracy & writing style rules
│   └── secondary/
│       ├── customer_pain_points.md  # Commute, renter, solo-lifting & subscription friction
│       ├── competitor_analysis.md   # Commercial gym & smart-gym competitor comparisons
│       └── home_fitness_trends.md   # Behavioral motivation levers & market trends
├── outputs/                         # Approved Markdown drafts saved from the CLI
├── src/
│   ├── document_processor.py        # Reads and cleans UTF-8 Markdown files
│   ├── knowledge_base.py            # Loads primary and secondary knowledge folders separately
│   ├── llm_integration.py           # Handles OpenAI API calls and error handling
│   ├── prompt_templates.py          # System prompt, format templates & revision builder
│   ├── content_pipeline.py          # Orchestrates context injection, revisions & saving
│   └── main.py                      # Interactive terminal menu
├── tests/
│   ├── __init__.py                  # Package marker for pytest discovery
│   └── test_kb.py                   # Unit tests for Markdown cleaning & KB separation
├── .env.example                     # Template for OPENAI_API_KEY configuration
├── PROJECT_REQUIREMENTS.md          # Project scope, rubric checklist & prompt iteration log
├── README.md                        # Project overview and usage guide
└── requirements.txt                 # Python dependencies
```

---

## Quick Start

### 1. Setup Environment
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your OpenAI API key:
```text
OPENAI_API_KEY=your_api_key_here
```

### 2. Run the Content Creator CLI
```powershell
python -m src.main
```
Select **`1` (Social Post)**, **`2` (Customer Email)**, or **`3` (Blog Outline)**, enter your topic, and review the draft using `[A]`, `[R]`, or `[Q]`.

### 3. Run Unit Tests
Verify Markdown cleaning and dual knowledge-base loading locally without spending API credits:
```powershell
pytest -v
```

---

## Documentation & Evaluation
- **`examples/comparison.md`:** Full side-by-side comparison tables contrasting generic AI outputs against Speediance AI drafts across governance, formatting, spec precision, and style compliance.
- **`PROJECT_REQUIREMENTS.md`:** MoSCoW scope, rubric alignment, Kanban progress milestones, and iterative prompt-engineering notes.