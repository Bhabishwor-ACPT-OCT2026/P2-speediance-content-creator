# Speediance AI Content Creator (MVP)

An automated, brand-aligned content generation CLI prototype built with Python and the OpenAI API (`gpt-4o-mini`). Rather than relying on generic zero-shot prompts, the pipeline injects dual Markdown knowledge bases—primary brand/product rules and secondary home-fitness market research—into structured prompt templates with a human-in-the-loop approval step.

> **Disclaimer:** This project is an independent educational prototype created for learning and portfolio demonstration. It is **not** affiliated with, sponsored by, or endorsed by Speediance.

---

## Project Architecture

```text
P2-speediance-content-creator/
├── config/
│   └── vscode_agent.json            # Workspace agent rules & safety guardrails
├── examples/
│   ├── generic_chatgpt_output.md    # Baseline generic LLM output
│   ├── speediance_system_output.md  # Grounded pipeline output
│   └── uniqueness_comparison.md     # Side-by-side rubric evaluation
├── knowledge_base/
│   ├── primary/                     # Speediance product positioning, persona & rules
│   └── secondary/                   # Home-fitness trends, pain points & competitors
├── outputs/                         # Approved Markdown content saved from CLI runs
├── src/
│   ├── document_processor.py        # UTF-8 Markdown reader & plain-text cleaner
│   ├── knowledge_base.py            # Dual KB loader with source provenance tags
│   ├── llm_integration.py           # OpenAI client wrapper with error handling
│   ├── prompt_templates.py          # System rules & 3 content-type prompt builders
│   ├── content_pipeline.py          # Orchestration, revision pass & file export
│   └── main.py                      # Interactive CLI entrypoint
├── .env.example                     # Environment variable template
├── PROJECT_REQUIREMENTS.md          # Scope, architecture & prompt tracking log
└── requirements.txt                 # Pinned Python dependencies