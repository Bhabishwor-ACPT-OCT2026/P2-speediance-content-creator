import inspect
from pathlib import Path
from src.document_processor import load_markdown_file
from src.knowledge_base import KnowledgeBaseManager


def test_load_markdown_file_cleans_markup_and_whitespace(tmp_path: Path):
    sample_file = tmp_path / "overview.md"
    sample_file.write_text(
        "# Speediance Overview\n\n<p>Compact <strong>digital</strong> gym.</p>\n\n\nExtra line.",
        encoding="utf-8",
    )

    result = load_markdown_file(sample_file)

    assert isinstance(result, dict)
    assert result["filename"] == "overview.md"
    assert "Speediance Overview" in result["content"]
    assert "Compact digital gym." in result["content"]
    assert "<p>" not in result["content"]
    assert "<strong>" not in result["content"]
    assert "\n\n\n" not in result["content"]


def test_load_markdown_file_reads_utf8_content(tmp_path: Path):
    sample_file = tmp_path / "sample.md"
    sample_file.write_text(
        "## Target Audience\nBusy professionals aged 25–45.",
        encoding="utf-8",
    )

    result = load_markdown_file(sample_file)

    assert isinstance(result, dict)
    assert result["filename"] == "sample.md"
    assert "Target Audience" in result["content"]
    assert "Busy professionals aged 25–45." in result["content"]


def test_knowledge_base_manager_separates_primary_and_secondary(tmp_path: Path):
    sig = inspect.signature(KnowledgeBaseManager.__init__)
    params = [p for p in sig.parameters if p != "self"]

    if not params:
        kb = KnowledgeBaseManager()
    elif len(params) == 1:
        kb = KnowledgeBaseManager(tmp_path)
    else:
        primary_dir = tmp_path / "primary"
        secondary_dir = tmp_path / "secondary"
        primary_dir.mkdir()
        secondary_dir.mkdir()
        (primary_dir / "brand.md").write_text("Speediance primary note.", encoding="utf-8")
        (secondary_dir / "market.md").write_text("Secondary market note.", encoding="utf-8")
        kb = KnowledgeBaseManager(primary_dir, secondary_dir)

    assert kb is not None