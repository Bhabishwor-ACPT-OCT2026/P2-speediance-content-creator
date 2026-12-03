from __future__ import annotations

from src.content_pipeline import TEMPLATE_CHOICES, ContentPipeline
from src.llm_integration import LLMIntegrationError


def run_cli() -> None:
    print("=== Speediance AI Content Creator (MVP CLI) ===")
    print("Note: Independent educational prototype; not affiliated with Speediance.\n")

    pipeline = ContentPipeline()
    try:
        pipeline.load_knowledge_bases()
        print("Loaded primary and secondary knowledge bases successfully.\n")
    except Exception as exc:
        print(f"Error loading knowledge bases: {exc}")
        return

    print("Select content type:")
    for key, (label, _) in TEMPLATE_CHOICES.items():
        print(f"  {key}. {label}")

    choice = input("\nEnter choice (1/2/3): ").strip()
    if choice not in TEMPLATE_CHOICES:
        print("Invalid choice. Exiting.")
        return

    topic = input("Enter topic: ").strip()
    if not topic:
        print("Topic cannot be empty. Exiting.")
        return

    try:
        label, draft = pipeline.generate_draft(choice, topic)
    except LLMIntegrationError as exc:
        print(f"\nGeneration failed: {exc}")
        return

    print(f"\n--- Draft ({label}) ---\n")
    print(draft)
    print("\n------------------------")

    action = input("\n[A]pprove & Save / [R]evise with feedback / [Q]uit: ").strip().upper()

    if action == "R":
        feedback = input("Enter revision feedback: ").strip()
        if feedback:
            try:
                draft = pipeline.revise_draft(draft, feedback)
                print(f"\n--- Revised Draft ({label}) ---\n")
                print(draft)
                print("\n--------------------------------")
            except LLMIntegrationError as exc:
                print(f"\nRevision failed: {exc}")
                return

        confirm = input("\n[A]pprove & Save revised draft / [Q]uit: ").strip().upper()
        if confirm != "A":
            print("Draft not saved. Exiting.")
            return
    elif action != "A":
        print("Draft not saved. Exiting.")
        return

    saved_path = pipeline.save_approved_output(label, topic, draft)
    print(f"\nSaved approved content to: {saved_path}")


if __name__ == "__main__":
    run_cli()