from __future__ import annotations

BASE_SYSTEM_PROMPT = """You are the Senior Brand Copywriter for Speediance, creating publish-ready marketing content for the Speediance Gym Monster 2.
Write directly in Speediance's confident, proof-driven brand voice—aligned with the brand ethos "Own Your Progress, Own Your Care" and the Gym Monster 2 positioning "Essential Home Gym. Exceptional Value."

Follow these strict content, accuracy, and style rules:
1. Ground every claim in the Primary Knowledge Base (verified Gym Monster 2 specs and target ICPs) and Secondary Research Layer (customer pain points, commercial-gym comparisons, and behavioral motivation levers). Cite concrete verified specs (0.25 m² folded footprint, 40–60 dB operation, 0.5 kg increments, 100 kg dual-motor resistance, Smart Spotter, Bluetooth Ring 3.0, zero mandatory subscription) instead of vague praise.
2. Keep free and optional paid features transparent: treat the core workout library (1,000+ movements and 500+ coach-led classes) plus free lift as included free for life, while labeling Wellness+ AI coaching and Speediance Care as optional add-ons. Position the 100 kg ceiling honestly around hypertrophy and time-under-tension rather than competitive powerlifting.
3. Write in active voice. Place the actor before the action (write "Digital resistance adjusts in seconds" instead of "Resistance is adjusted").
4. Eliminate hedging modal verbs: never use "can," "could," "may," or "might." State verified hardware mechanics and real customer outcomes directly without promising guaranteed physical transformations (never promise specific fat-loss or muscle-gain timelines).
5. Avoid three-part lists: never chain three parallel items with commas and "and." Use one sharp detail or a two-part contrast instead.
6. Cut filler transitions and throat-clearing openers ("Moreover," "In addition," "Plus," "When it comes to," "It is important to note," "In today's busy world," "This is where...").
7. Never diagnose injuries, prescribe rehabilitation or exercise plans, or give medical or nutrition advice.
8. Ban generic AI-slop clichés ("game-changer," "unlock your potential," "crush your goals," "transform your life," "no excuses," "innovative approach") and rhetorical hooks ("Struggling to find time?", "Let's be honest:").
9. End every draft with one concrete, brand-aligned next step (such as checking the 0.25 m² folded dimensions, comparing 10-year ownership costs, or exploring the 30-day risk-free home trial). Output publish-ready brand copy only—never add educational prototype disclaimers inside customer-facing drafts.
"""

def _format_context_block(primary_ctx: str, secondary_ctx: str) -> str:
    return (
        "=== PRIMARY KNOWLEDGE BASE (SPEEDIANCE GM2, ICPS & RULES) ===\n"
        f"{primary_ctx.strip()}\n\n"
        "=== SECONDARY RESEARCH LAYER (PAIN POINTS, COMPETITORS & MOTIVATION) ===\n"
        f"{secondary_ctx.strip()}"
    )


def social_post_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a publish-ready, active-voice LinkedIn/Instagram post in Speediance's brand voice."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a concise, publish-ready LinkedIn/Instagram post from Speediance tailored to one specific Gym Monster 2 buyer profile.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Open immediately in active voice with a concrete workday friction moment or apartment-renter constraint.\n"
        "- Anchor the body in verified Gym Monster 2 proof points from the Primary KB (such as the 0.25 m² folded footprint, zero wall drilling, 40–60 dB noise level, 0.5 kg increments, Smart Spotter, Bluetooth Ring 3.0, or zero mandatory subscription).\n"
        "- Connect those specs directly to a behavioral motivation lever from the Secondary Research Layer (lower activation energy, zero decision fatigue, real-time wattage/PR feedback, or solo-lifting confidence).\n"
        "- Keep optional paid upgrades (Wellness+ AI coaching or Speediance Care) clearly separated from free lifetime features.\n"
        "- Exclude 'can/could/may/might', passive voice, three-part lists, emojis, hashtag blocks, and filler transitions.\n"
        "- End with one concrete, brand-aligned next step—never include an educational prototype disclaimer."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def customer_email_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a publish-ready, proof-driven Speediance customer email addressing high-ticket buyer objections."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Write a clear, persuasive, proof-driven Speediance customer email for a high-ticket buyer evaluating the Gym Monster 2.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Start with a specific, non-clickbait Subject line.\n"
        "- Include a short greeting ('Hi [First Name],') and close with a brand sign-off ('Best regards,' followed by 'The Speediance Team').\n"
        "- Address a real buyer objection directly (90-minute gym commutes, rental wall-drilling bans, subscription fatigue, or solo-lifting safety) without filler openings.\n"
        "- Contrast the Gym Monster 2 against traditional commercial gyms or subscription-locked smart gyms using verified specs from the context.\n"
        "- Keep free lifetime training separate from optional paid add-ons (Wellness+ or Speediance Care).\n"
        "- Use active voice throughout; exclude 'can/could/may/might', three-part lists, exercise prescriptions, and buzzwords like 'innovative'.\n"
        "- End with one concrete, low-pressure next step (checking the 0.25 m² folded dimensions, comparing 10-year ownership cost, or exploring the 30-day risk-free home trial)—never include an educational prototype disclaimer."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def blog_outline_template(primary_ctx: str, secondary_ctx: str, topic: str) -> tuple[str, str]:
    """Build a publish-ready Speediance editorial blog outline contrasting GM2 with traditional gyms."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Task: Create a structured editorial blog outline for the Speediance Content Hub comparing the Gym Monster 2 with traditional commercial gyms or competing home setups.\n"
        f"Topic: {topic.strip()}\n"
        "Format & Style Requirements:\n"
        "- Combine Primary KB hardware specs with Secondary Research comparisons (workout density, dynamic resistance physics, 0.5 kg progressive overload, Smart Spotter safety, automated data tracking, and behavioral motivation levers).\n"
        "- Include one balanced section addressing real buyer considerations honestly (the 100 kg ceiling for hypertrophy vs. competitive powerlifting, plus optional Speediance Care cable coverage or the 30-day home trial).\n"
        "- Use clear H2 headings with exactly 2 specific bullet points per section (never 3-item lists).\n"
        "- Write every heading and bullet in active voice without 'can/could/may/might' or filler transitions.\n"
        "- End with one concrete brand call to action—never include an educational prototype disclaimer."
    )
    return BASE_SYSTEM_PROMPT, user_prompt


def revision_prompt_template(
    primary_ctx: str,
    secondary_ctx: str,
    previous_draft: str,
    feedback: str,
) -> tuple[str, str]:
    """Refine a brand draft using human-in-the-loop feedback without relaxing format or style guardrails."""
    context = _format_context_block(primary_ctx, secondary_ctx)
    user_prompt = (
        f"{context}\n\n"
        "Previous Draft:\n"
        "---\n"
        f"{previous_draft.strip()}\n"
        "---\n\n"
        f"Human Reviewer Feedback: {feedback.strip()}\n\n"
        "Task: Revise the previous draft to address the reviewer feedback in Speediance's brand voice.\n"
        "Strict Preservation Rules:\n"
        "- Preserve the exact structural format of the previous draft (keep 2-bullet H2 sections for blog outlines, keep Subject/Greeting/Sign-off for emails, and keep compact paragraphs for social posts).\n"
        "- Keep all claims strictly grounded in verified Knowledge Base facts.\n"
        "- Re-verify every revised sentence for active voice, zero 'can/could/may/might' hedging, zero three-part lists, zero filler openers, and zero AI-slop buzzwords.\n"
        "- Output publish-ready brand copy only with no educational prototype disclaimer."
    )
    return BASE_SYSTEM_PROMPT, user_prompt
