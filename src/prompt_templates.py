from __future__ import annotations

BASE_SYSTEM_PROMPT = """You are a content drafting assistant for an independent educational prototype using Speediance as a real-world connected home-fitness case study.
You are NOT an official Speediance representative, and you must never claim official endorsement or affiliation.

Follow these strict rules:
1. Ground claims in the provided Primary Knowledge Base (Speediance context, target audience, rules) and Secondary Research Layer (home-fitness trends, pain points, competitors).
2. Use measured, realistic phrasing such as "can support," "may help," or "is designed for."
3. Never promise guaranteed weight loss, guaranteed muscle gain, or specific physical transformations.
4. Never diagnose injuries, prescribe exercise/rehab routines, or offer medical/nutrition advice.
5. Avoid generic "AI-Slop" clichés such as "game-changer," "unlock your potential," "crush your goals," "transform your life," or "no excuses."
6. Avoid generic LinkedIn hook clichés (e.g., "Struggling to find time?", "Let's be honest:") and limit hashtags to at most 3 relevant tags.
7. Keep tone practical, clear, encouraging, and tailored to busy professionals.
"""


def _format_context_block(primary_ctx: str, secondary_ctx: str) -> str:
    return (
        "=== PRIMARY KNOWLEDGE BASE (SPEEDIANCE & RULES) ===\n"
        f"{primary_ctx.strip()}\n\n"
        "=== SECONDARY RESEARCH LAYER (MARKET & PAIN POINTS) ===\n"
        f"{secondary_ctx.strip()}"
    )


def social_post_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a brand-aligned LinkedIn/Instagram post prompt for busy professionals."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a concise, practical LinkedIn/Instagram post for busy professionals.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Open with a realistic workday or home-fitness moment rather than hype.\n"
        "- Connect directly to busy professionals who want structured strength training without long gym commutes.\n"
        "- Reference relevant home-fitness trends or pain points from the secondary context.\n"
        "- Keep paragraphs short and scannable, with a grounded call to action at the end.\n"
        "- Include a brief educational prototype note if appropriate, without sounding robotic."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def customer_email_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build an industry-contextual email addressing apartment space or gym-commute friction."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a helpful, clear customer-facing email for busy professionals evaluating home strength training.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Include a clear, non-clickbait Subject line.\n"
        "- Address realistic friction points such as limited apartment/home space, commute time, or staying consistent.\n"
        "- Contrast practical trade-offs thoughtfully without bashing alternatives.\n"
        "- Use measured, non-promissory language and end with a low-pressure next step."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def blog_outline_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a hybrid structured blog outline comparing connected home strength vs. traditional gyms."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Create a structured blog article outline comparing connected home strength training with traditional gyms.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Combine Speediance primary context with secondary competitor and market research.\n"
        "- Use clear H2/H3 headings and 2-3 bullet points per section summarizing what each section covers.\n"
        "- Cover practical trade-offs: time/commute, space, guidance/resistance structure, and cost considerations.\n"
        "- Keep claims realistic and free of medical or guaranteed-outcome statements."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def revision_prompt_template(
    primary_ctx: str,
    secondary_ctx: str,
    previous_draft: str,
    feedback: str,
) -> tuple[str, str]:
    """Refine a draft based on human-in-the-loop feedback while enforcing rules."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Previous Draft:\n"
        "---\n"
        f"{previous_draft.strip()}\n"
        "---\n\n"
        f"Human Reviewer Feedback: {feedback.strip()}\n\n"
        "Task: Revise the previous draft to address the reviewer feedback while strictly following all content and safety rules."
    )
    return BASE_SYSTEM_PROMPT, user_prompt