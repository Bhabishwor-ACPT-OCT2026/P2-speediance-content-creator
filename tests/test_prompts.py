"""Unit tests verifying prompt template structure, brand voice, and safety guardrails."""

from src.prompt_templates import (
    BASE_SYSTEM_PROMPT,
    blog_outline_template,
    customer_email_template,
    revision_prompt_template,
    social_post_template,
)

SAMPLE_PRIMARY = "=== SOURCE: brand_and_products.md ===\nSpeediance Gym Monster 2 folds to 0.25 m²."
SAMPLE_SECONDARY = "=== SOURCE: customer_pain_points.md ===\nBusy professionals lose 90 minutes to gym commutes."


def test_base_system_prompt_enforces_brand_voice_and_rules():
    assert "Senior Brand Copywriter for Speediance" in BASE_SYSTEM_PROMPT
    assert "Own Your Progress, Own Your Care" in BASE_SYSTEM_PROMPT
    assert "active voice" in BASE_SYSTEM_PROMPT.lower()
    assert "never add educational prototype disclaimers" in BASE_SYSTEM_PROMPT.lower()


def test_all_templates_inject_context_and_forbid_output_disclaimers():
    templates = [
        social_post_template(SAMPLE_PRIMARY, SAMPLE_SECONDARY, "Apartment gym consistency"),
        customer_email_template(SAMPLE_PRIMARY, SAMPLE_SECONDARY, "No mandatory subscriptions"),
        blog_outline_template(SAMPLE_PRIMARY, SAMPLE_SECONDARY, "GM2 vs commercial gyms"),
    ]

    for system_prompt, user_prompt in templates:
        assert system_prompt == BASE_SYSTEM_PROMPT
        assert "0.25 m²" in user_prompt
        assert "90 minutes" in user_prompt
        assert "never include an educational prototype disclaimer" in user_prompt.lower()


def test_customer_email_template_requires_brand_signoff():
    _, user_prompt = customer_email_template(
        SAMPLE_PRIMARY, SAMPLE_SECONDARY, "Zero wall drilling"
    )
    assert "Subject" in user_prompt
    assert "Hi [First Name]," in user_prompt
    assert "The Speediance Team" in user_prompt


def test_revision_template_preserves_format_and_feedback():
    _, user_prompt = revision_prompt_template(
        SAMPLE_PRIMARY,
        SAMPLE_SECONDARY,
        "Previous draft text.",
        "Highlight the 40-60 dB noise level.",
    )
    assert "Previous draft text." in user_prompt
    assert "Highlight the 40-60 dB noise level." in user_prompt
    assert "Preserve the exact structural format" in user_prompt
    assert "no educational prototype disclaimer" in user_prompt.lower()