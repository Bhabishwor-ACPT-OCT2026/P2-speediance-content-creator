from __future__ import annotations

from pathlib import Path

from src.document_processor import load_markdown_file


class KnowledgeBaseManager:
    """Loads and separates primary brand context and secondary market research."""

    def __init__(self, base_dir: Path | str = Path("knowledge_base")) -> None:
        self.base_dir = Path(base_dir)
        self.primary_dir = self.base_dir / "primary"
        self.secondary_dir = self.base_dir / "secondary"

    def _load_folder(self, folder: Path, label: str) -> str:
        if not folder.exists() or not folder.is_dir():
            raise FileNotFoundError(f"{label} knowledge base directory not found: {folder}")

        md_files = sorted(folder.glob("*.md"))
        if not md_files:
            raise FileNotFoundError(f"No Markdown (.md) files found in {folder}")

        blocks: list[str] = []
        for md_file in md_files:
            doc = load_markdown_file(md_file)
            blocks.append(f"=== SOURCE: {doc['filename']} ===\n{doc['content']}")

        return "\n\n".join(blocks)

    def load_primary(self) -> str:
        """Return combined text from primary Speediance knowledge-base files."""
        return self._load_folder(self.primary_dir, "Primary")

    def load_secondary(self) -> str:
        """Return combined text from secondary home-fitness research files."""
        return self._load_folder(self.secondary_dir, "Secondary")