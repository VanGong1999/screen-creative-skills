#!/usr/bin/env python3
"""Search distilled tips, guides, articles, creators, styles, and handbooks."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ai_film_paths import find_pack_root


INDEXES = {
    "styles": "style_catalog.jsonl",
    "tips": "tips_index.jsonl",
    "guides": "guides_index.jsonl",
    "articles": "articles_index.jsonl",
    "creators": "creators_index.jsonl",
    "handbooks": "handbooks_index.jsonl",
    "failures": "assets/failure_cases_and_fixes_db.jsonl",
}

ALIASES = {
    "王家卫": ["wong kar", "wong_kar", "step printing", "step-printing", "抽帧"],
    "库布里克": ["kubrick", "one-point", "onepoint"],
    "韦斯安德森": ["wes anderson", "wes_anderson"],
    "吉卜力": ["ghibli"],
    "新海诚": ["shinkai"],
    "短剧": ["shortdrama", "竖屏", "micro-drama", "霸总"],
    "漫剧": ["manju", "donghua", "动态漫"],
    "赛博朋克": ["cyberpunk", "neon"],
    "国风": ["guofeng", "wuxia", "水墨"],
    "锁脸": ["consistency", "pulid", "lora", "变脸"],
    "口型": ["lipsync", "latentsync", "infinitetalk"],
}


def expand(query: str) -> list[str]:
    q = query.lower().strip()
    terms = [q]
    for key, vals in ALIASES.items():
        if key in query or key.lower() in q:
            terms.extend(v.lower() for v in vals)
    terms.extend(t for t in q.replace("/", " ").split() if t)
    # unique preserve order
    out = []
    for t in terms:
        if t and t not in out:
            out.append(t)
    return out


def blob(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False).lower()


def score(text: str, terms: list[str]) -> int:
    return sum(text.count(t) for t in terms)


def main() -> int:
    parser = argparse.ArgumentParser(description="Search AI Film Studio knowledge indexes")
    parser.add_argument("query", help="keywords, e.g. 锁脸 / wong kar wai / 短剧钩子")
    parser.add_argument("--in", dest="scope", default="all", choices=["all", *INDEXES])
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    root = find_pack_root()
    terms = expand(args.query)
    scopes = list(INDEXES) if args.scope == "all" else [args.scope]
    hits = []
    for scope in scopes:
        path = root / "knowledge" / INDEXES[scope]
        if not path.exists():
            continue
        ranked = []
        with path.open(encoding="utf-8") as f:
            for line in f:
                obj = json.loads(line)
                text = blob(obj)
                s = score(text, terms)
                if s:
                    ranked.append((s, obj))
        ranked.sort(key=lambda x: -x[0])
        for _, obj in ranked[: args.limit]:
            hits.append((scope, obj))
    if not hits:
        print("无命中。可换同义词，或改用 scripts/search_corpus.py 检索全量提示词。")
        return 1
    for scope, obj in hits:
        title = (
            obj.get("sub_style")
            or obj.get("title")
            or obj.get("username")
            or obj.get("symptom")
            or obj.get("id")
            or obj.get("path")
        )
        excerpt = (
            obj.get("recipe")
            or obj.get("excerpt")
            or obj.get("text")
            or obj.get("fixed_prompt_example")
            or obj.get("bio")
            or ""
        )
        print(f"[{scope}] {title}")
        if excerpt:
            print(str(excerpt)[:280].replace("\n", " "))
        if obj.get("family"):
            print(f"  family={obj['family']} count={obj.get('count')}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
