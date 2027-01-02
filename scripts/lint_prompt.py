#!/usr/bin/env python3
"""Pre-flight lint for AI video prompts using corpus anti-patterns."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ai_film_paths import find_pack_root

NEGATION = re.compile(
    r"\b(no|not|without|don't|do not|never)\b|不要|没有|无|禁止|避免出现",
    re.I,
)
AI_SLOP = re.compile(
    r"\b(8k|16k|masterpiece|best quality|ultra[- ]?realistic|hyperrealistic|award[- ]winning)\b",
    re.I,
)
MULTI_CAM = re.compile(
    r"(dolly|push in|zoom in).{0,40}(pan|orbit|whip|crane)|(pan|orbit).{0,40}(dolly|zoom)",
    re.I,
)
CUT_WORDS = re.compile(r"接着镜头切到|then cut to|cut to|镜头切换到", re.I)
MULTI_ACTION = re.compile(r"(然后|接着|随后|then|after that).{0,20}(然后|接着|随后|then)", re.I)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt", nargs="?", help="prompt text; omit to read stdin")
    parser.add_argument("--file", type=Path)
    args = parser.parse_args()
    if args.file:
        text = args.file.read_text(encoding="utf-8")
    elif args.prompt:
        text = args.prompt
    else:
        text = sys.stdin.read()
    issues = []
    if NEGATION.search(text):
        issues.append("否定词反噬：改成正向可见状态，例如 clean-shaven / bare eyes / empty alley。")
    if AI_SLOP.search(text):
        issues.append("AI味堆砌：删掉 8k/masterpiece/hyperrealistic，改写焦段、光源方向和材质。")
    if MULTI_CAM.search(text):
        issues.append("单镜多运镜冲突：5–8 秒只保留一个主运镜。")
    if CUT_WORDS.search(text):
        issues.append("单镜提示词含切镜指令：需要一镜到底时删掉“接着镜头切到”。")
    if MULTI_ACTION.search(text):
        issues.append("多动作过载：拆成多镜，每镜只保留一个核心动作。")
    if len(text) > 1800:
        issues.append("提示词过长：视频模型后半段容易丢指令，压到六层结构。")
    if not re.search(r"\b(\d{2}mm|close-up|medium shot|wide|特写|中景|全景|近景)\b", text, re.I):
        issues.append("缺少景别/焦段：至少写明景别或焦距。")
    root = find_pack_root()
    anti = json.loads((root / "knowledge/assets/prompt_antipatterns_before_after.json").read_text())
    for pair in anti.get("pairs", []):
        bad = pair.get("bad_prompt") or ""
        # flag only if several distinctive tokens from a known bad prompt appear
        tokens = [t for t in re.findall(r"[A-Za-z\u4e00-\u9fff]{4,}", bad)[:6]]
        if tokens and sum(t.lower() in text.lower() for t in tokens) >= 4:
            issues.append(f"接近已知反例 {pair.get('id')}: {pair.get('antipattern_name')}")
    if not issues:
        print("PASS  未发现高频翻车模式。仍需人工检查：单镜单动作、先锁首帧、Logo/小字后期贴。")
        return 0
    print("FAIL")
    for item in issues:
        print("-", item)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
