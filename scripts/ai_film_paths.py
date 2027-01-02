#!/usr/bin/env python3
"""Resolve the AI Film Studio pack root from any install location."""

from __future__ import annotations

import os
from pathlib import Path


def find_pack_root(start: Path | None = None) -> Path:
    env = os.environ.get("AI_FILM_HOME")
    if env:
        p = Path(env).expanduser().resolve()
        if (p / "knowledge" / "style_catalog.jsonl").exists():
            return p
    here = (start or Path(__file__)).resolve()
    candidates = [here.parent, here.parent.parent, Path.cwd(), Path.home() / ".ai-film-studio"]
    for base in [here, *here.parents]:
        candidates.append(base)
    seen = set()
    for cand in candidates:
        cand = cand.resolve()
        if cand in seen:
            continue
        seen.add(cand)
        if (cand / "knowledge" / "style_catalog.jsonl").exists():
            return cand
    raise FileNotFoundError(
        "找不到技能包 knowledge/。请在仓库根目录运行命令，或设置 AI_FILM_HOME 指向仓库根目录。"
    )
