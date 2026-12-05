from __future__ import annotations

BASE_SYSTEM_PROMPT = """You are a content drafting assistant for an independent educational prototype using Speediance as a real-world connected home-fitness case study.
You are NOT an official Speediance representative, and you must never claim official endorsement or affiliation.

Follow these strict content and style rules:
1. Ground claims in the provided Primary Knowledge Base (Speediance context, target audience, rules) and Secondary Research Layer (home-fitness trends, pain points, competitors).
2. Write in active voice. Avoid passive constructions (e.g., write "Digital resistance adjusts in seconds" instead of "Resistance can be adjusted").
3. Eliminate hedging modal verbs: do NOT use "can," "could," "may," or "might." State concrete product capabilities and practical facts directly without promising guaranteed physical outcomes (e.g., never promise weight loss or muscle gain).
4. Avoid three-part phrasing (tricolons such as "fast, simple, and effective" or "commutes, crowds, and clutter"). Use single, specific details or two-item contrasts instead.
5. Cut filler words and throat-clearing phrases (e.g., "Moreover," "In addition," "Plus," "When it comes to," "It is important to note," "In today's busy world," "This is where...").
6. Never diagnose injuries, prescribe exercise/rehab routines, or offer medical/nutrition advice.
7. Avoid generic "AI-Slop" clichés ("game-changer," "unlock your potential," "crush your goals," "transform your life," "no excuses") and generic rhetorical hooks ("Struggling to find time?", "Let's be honest:").
8. End with a concrete, specific next step—never a generic closing slogan or open-ended engagement bait.
"""


def _format_context_block(primary_ctx: str, secondary_ctx: str) -> str:
    return (
        "=== PRIMARY KNOWLEDGE BASE (SPEEDIANCE & RULES) ===\n"
        f"{primary_ctx.strip()}\n\n"
        "=== SECONDARY RESEARCH LAYER (MARKET & PAIN POINTS) ===\n"
        f"{secondary_ctx.strip()}"
    )


def social_post_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a direct, active-voice LinkedIn/Instagram post for busy professionals."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a concise, direct LinkedIn/Instagram post for busy professionals.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Open immediately with a specific workday or home-training detail in active voice.\n"
        "- Address busy professionals who train in compact apartments without a gym commute.\n"
        "- Reference concrete digital resistance or guided-workout features from the primary context.\n"
        "- Strictly avoid 'can/could/may', three-part lists, passive voice, and filler transitions.\n"
        "- End with one specific, grounded action and a brief non-affiliation note."
    )
    return BASE_SYSTEM_PROMPT, user_prompt

def customer_email_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a crisp, active-voice customer email with a greeting, body, and sign-off."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a clear, direct customer email for busy professionals evaluating home strength training.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Start with a specific, non-clickbait Subject line.\n"
        "- Include a short greeting (e.g., 'Hi [Name],') and end with a simple sign-off (e.g., 'Best regards,').\n"
        "- Address apartment space limits or gym-commute friction directly without filler openings.\n"
        "- Use active voice and concrete product mechanics (digital resistance, compact footprint) without 'can/could/may' or buzzwords like 'innovative'.\n"
        "- Avoid three-part phrasing and end with a concrete, low-pressure next step."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def blog_outline_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build an active-voice blog outline comparing connected home strength vs. traditional gyms."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Create a structured blog article outline comparing connected home strength training with traditional gyms.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Combine Speediance primary context with secondary competitor and market research.\n"
        "- Use clear H2/H3 headings and 2 specific bullet points per section (avoid three-part lists).\n"
        "- Write every heading and bullet in active voice without 'can/could/may' or filler words.\n"
        "- End with a concrete takeaway rather than a generic summary."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def revision_prompt_template(
    primary_ctx: str,
    secondary_ctx: str,
    previous_draft: str,
    feedback: str,
) -> tuple[str, str]:
    """Refine a draft based on human-in-the-loop feedback while enforcing all rules."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Previous Draft:\n"
        "---\n"
        f"{previous_draft.strip()}\n"
        "---\n\n"
        f"Human Reviewer Feedback: {feedback.strip()}\n\n"
        "Task: Revise the previous draft to address the reviewer feedback while strictly enforcing active voice, zero 'can/could/may' hedging, zero three-part phrasing, and zero filler words."
    )
    return BASE_SYSTEM_PROMPT, user_prompt