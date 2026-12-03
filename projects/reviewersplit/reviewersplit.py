"""reviewersplit — the reviewer never receives the author scratchpad."""
from __future__ import annotations

from pathlib import Path


def write_author(root: Path, scratch: str, diff: str, spec: str) -> None:
    if not diff.strip() or not spec.strip():
        raise ValueError("diff and spec required")
    author = root / "author"
    author.mkdir(parents=True, exist_ok=True)
    (author / "scratch.md").write_text(scratch, encoding="utf-8")
    (author / "diff.patch").write_text(diff, encoding="utf-8")
    (author / "spec.md").write_text(spec, encoding="utf-8")


def reviewer_view(root: Path) -> dict:
    author = root / "author"
    return {
        "diff": (author / "diff.patch").read_text(encoding="utf-8"),
        "spec": (author / "spec.md").read_text(encoding="utf-8"),
    }
