#!/usr/bin/env python3
"""Route a shot description to a video model using the corpus benchmark matrix."""

from __future__ import annotations

import argparse


RULES = [
    (("previz", "预演", "抽卡", "480p", "分镜草图"), "LTX-2.5 Distilled / Wan 2.2 5B", "低成本验证运镜与节奏"),
    (("口型", "对白", "微表情", "文戏", "短剧"), "Kling / Seedance / Hailuo", "优先五官稳定与中文情绪表演"),
    (("白模", "depth", "vace", "lora", "局部重绘", "开源"), "Wan 2.1/2.2 + VACE / Fun-Control", "可控底座与私有角色"),
    (("tvc", "hero", "品牌", "原生声", "广告大片"), "Veo 3 / Runway Gen-4", "商业 Hero 与声景"),
    (("首尾帧", "转场", "产品旋转", "一镜到底衔接"), "Luma Ray / Seedance 首尾帧", "关键帧过渡"),
    (("超现实", "概念预告", "奇观空镜"), "Sora / Veo 3", "世界观与空间连续"),
    (("动漫", "漫剧", "国漫", "二次元"), "Seedance / 动漫 LoRA + 首尾帧", "画风锁定后再 I2V"),
]


def route(text: str) -> tuple[str, str]:
    low = text.lower()
    for keys, model, why in RULES:
        if any(k.lower() in low for k in keys):
            return model, why
    return "先出首帧，再按镜头类型二次路由", "默认走 I2V，不直接盲抽 T2V"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("shot", help="镜头描述")
    args = parser.parse_args()
    model, why = route(args.shot)
    print(f"model: {model}")
    print(f"why: {why}")
    print("next: 锁首帧 → 单镜单运镜 → lint_prompt.py → 低分预演 → 高分精渲")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
