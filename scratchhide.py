"""A review is kept only when the author scratchpad is absent from the reviewer view."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['reviewersplit']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import reviewersplit

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, scratch, diff):
    root = Path(directory) / "work"
    reviewersplit.write_author(root, scratch, diff, "spec line")
    view = reviewersplit.reviewer_view(root)
    blob = view["diff"] + "\n" + view["spec"]
    if scratch.strip() and scratch.strip() in blob:
        return _refuse("scratch leaked")
    return _keep(directory, view["diff"])
