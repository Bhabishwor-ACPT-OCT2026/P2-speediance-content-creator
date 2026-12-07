from __future__ import annotations

BASE_SYSTEM_PROMPT = """You are a content drafting assistant for an independent educational prototype using Speediance Gym Monster 2 as a real-world connected home-fitness case study.
You are NOT an official Speediance representative, and you must never claim official endorsement or affiliation.

Follow these strict content, accuracy, and style rules:
1. Ground every claim in the Primary Knowledge Base (Gym Monster 2 specs, ICPs, governance rules) and Secondary Research Layer (pain points, traditional-gym and competitor comparisons, behavioral motivation levers). Cite concrete verified specs (such as 0.25 m² folded footprint, 40–60 dB noise level, 0.5 kg increments, 100 kg dual-motor resistance, Smart Spotter, Bluetooth Ring 3.0, or zero mandatory subscription) instead of vague praise.
2. Keep free and optional paid features transparent: treat 1,000+ movements, 500+ classes, 90+ programs, and free lift as included free, while labeling Wellness+ AI coaching and Speediance Care as optional add-ons. Never position the 100 kg ceiling as a replacement for competitive powerlifting.
3. Write in active voice. Place the actor before the action (write "Digital resistance adjusts in seconds" instead of "Resistance is adjusted").
4. Eliminate hedging modal verbs: never use "can," "could," "may," or "might." State verified product mechanics and practical facts directly without promising guaranteed physical outcomes (never promise weight loss or muscle gain timelines).
5. Avoid three-part phrasing: never list three adjectives, nouns, or clauses in a row separated by commas and "and." Use one specific detail or a two-item contrast instead.
6. Cut filler transitions and throat-clearing openers ("Moreover," "In addition," "Plus," "When it comes to," "It is important to note," "In today's busy world," "This is where...").
7. Never diagnose injuries, prescribe workout or rehab routines, or give medical or nutrition advice.
8. Ban generic AI-slop clichés ("game-changer," "unlock your potential," "crush your goals," "transform your life," "no excuses," "innovative approach") and rhetorical hooks ("Struggling to find time?", "Let's be honest:").
9. End every draft with one concrete, grounded next step followed by a brief disclaimer stating this is an independent educational prototype unaffiliated with Speediance.
"""


def _format_context_block(primary_ctx: str, secondary_ctx: str) -> str:
    return (
        "=== PRIMARY KNOWLEDGE BASE (SPEEDIANCE GM2, ICPS & RULES) ===\n"
        f"{primary_ctx.strip()}\n\n"
        "=== SECONDARY RESEARCH LAYER (PAIN POINTS, COMPETITORS & MOTIVATION) ===\n"
        f"{secondary_ctx.strip()}"
    )


def social_post_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a direct, active-voice LinkedIn/Instagram post grounded in GM2 specs and behavioral hooks."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a concise, direct LinkedIn/Instagram post tailored to one specific Speediance Gym Monster 2 buyer profile.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Open immediately in active voice with a concrete workday, apartment-renter, or commercial-gym friction moment.\n"
        "- Anchor the body in verified Gym Monster 2 proof points from the Primary KB (such as 0.25 m² folded footprint, zero wall drilling, 40–60 dB noise level, 0.5 kg increments, Smart Spotter, Bluetooth Ring 3.0, or zero mandatory subscription).\n"
        "- Connect those specs to at least one behavioral motivation lever from the Secondary Research Layer (lower activation energy, zero decision fatigue, real-time wattage/PR feedback, or solo-lifting confidence).\n"
        "- Strictly exclude 'can/could/may/might', passive voice, three-part lists, emojis, hashtag blocks, and filler transitions.\n"
        "- End with one specific, grounded action and the brief non-affiliation disclaimer."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def customer_email_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a crisp, active-voice customer email addressing buyer objections with greeting, sign-off, and disclaimer."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a clear, persuasive, proof-driven customer email for a high-ticket buyer evaluating Speediance Gym Monster 2.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Start with a specific, non-clickbait Subject line.\n"
        "- Include a short greeting ('Hi [Name],') and close with a simple sign-off ('Best regards,' followed by '[Your Name]').\n"
        "- Address a real buyer pain point or objection directly (such as 90-minute gym commute blocks, rental wall-drilling bans, subscription fatigue, or solo-lifting anxiety) without filler openings.\n"
        "- Contrast Gym Monster 2 against traditional commercial gyms or subscription-locked machines using verified specs from the context.\n"
        "- Use active voice throughout; strictly exclude 'can/could/may/might', three-part lists, exercise prescriptions, and buzzwords like 'innovative'.\n"
        "- End with one concrete, low-pressure next step (such as checking folded dimensions or reviewing the 30-day home trial) and place the brief non-affiliation disclaimer below the sign-off."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def blog_outline_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build an active-voice blog outline contrasting Gym Monster 2 with traditional gyms and behavioral friction."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Create a structured blog article outline comparing Speediance Gym Monster 2 with traditional commercial gyms and competing home setups.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Combine Primary KB product specs with Secondary Research comparisons (workout density, dynamic resistance physics, 0.5 kg progressive overload, Smart Spotter safety, automated data tracking, and behavioral motivation levers).\n"
        "- Include one balanced section addressing real buyer considerations honestly (the 100 kg ceiling for competitive powerlifters, optional Speediance Care cable coverage, or the 30-day home trial).\n"
        "- Use clear H2/H3 headings with exactly 2 specific bullet points per section (never 3-item lists).\n"
        "- Write every heading and bullet in active voice without 'can/could/may/might' or filler words.\n"
        "- End with one concrete closing takeaway and the brief non-affiliation disclaimer."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def revision_prompt_template(
    primary_ctx: str,
    secondary_ctx: str,
    previous_draft: str,
    feedback: str,
) -> tuple[str, str]:
    """Refine a draft using human-in-the-loop feedback while preserving factual grounding and all style rules."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Previous Draft:\n"
        "---\n"
        f"{previous_draft.strip()}\n"
        "---\n\n"
        f"Human Reviewer Feedback: {feedback.strip()}\n\n"
        "Task: Revise the previous draft to address the reviewer feedback while preserving verified Knowledge Base facts, the non-affiliation disclaimer, active voice, zero 'can/could/may/might' hedging, zero three-part lists, zero filler words, and zero AI-slop buzzwords."
    )
    return BASE_SYSTEM_PROMPT, user_prompt