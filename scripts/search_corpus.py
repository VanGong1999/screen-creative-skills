#!/usr/bin/env python3
"""Search the local full prompt corpus when prompts/*.jsonl is present."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ai_film_paths import find_pack_root


def iter_prompt_files(root: Path):
    prompts = root / "prompts"
    if not prompts.exists():
        return
    preferred = [
        prompts / "all_prompts_merged.jsonl",
        *sorted(prompts.glob("round*_new_prompts.jsonl")),
        prompts / "video_prompts_lora.jsonl",
        prompts / "image_prompts_lora.jsonl",
    ]
    seen = set()
    for path in preferred:
        if path.exists() and path not in seen:
            seen.add(path)
            yield path


def main() -> int:
    parser = argparse.ArgumentParser(description="Search full local prompt corpus")
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--style", default="")
    parser.add_argument("--modality", default="")
    parser.add_argument("--limit", type=int, default=6)
    args = parser.parse_args()
    root = find_pack_root()
    files = list(iter_prompt_files(root))
    if not files:
        print("完整提示词库不在本机。请使用 knowledge/style_catalog.jsonl 中的样例，或把 SSD 语料挂载到仓库 prompts/。")
        return 2
    q = args.query.lower().strip()
    style = args.style.lower().strip()
    modality = args.modality.lower().strip()
    n = 0
    # Prefer merged file only to avoid duplicate scans.
    path = files[0]
    with path.open(encoding="utf-8", errors="ignore") as f:
        for line in f:
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            sid = str(obj.get("sub_style") or obj.get("style") or "")
            prompt = str(obj.get("prompt") or "")
            if style and style not in sid.lower() and style not in str(obj.get("macro_style") or "").lower():
                continue
            if modality and modality not in str(obj.get("modality") or "").lower():
                continue
            hay = f"{sid} {prompt}".lower()
            if q and q not in hay:
                continue
            print(f"style={sid} modality={obj.get('modality')} model={obj.get('model') or obj.get('model_family')}")
            print(prompt[:500].replace("\n", " "))
            print()
            n += 1
            if n >= args.limit:
                break
    if n == 0:
        print("语料库无命中。")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
