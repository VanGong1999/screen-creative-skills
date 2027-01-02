#!/usr/bin/env python3
"""
FrameWeave Enterprise AI Video Evaluation Scorer (FW-VES v1.0)
Zero-dependency Python 3 CLI tool that ingests VBench objective metrics,
VLM judge scores, and human director blind-test scores (1-5), applies
hard veto gates, computes composite 0-100 scores, ranks models, and
generates actionable diagnostic repair recommendations.
"""

import argparse
import json
import sys
from typing import Any, Dict, List, Tuple

LAYER_WEIGHTS = {
    "objective": 0.35,
    "vlm": 0.25,
    "director": 0.40,
}

OBJECTIVE_WEIGHTS = {
    "subject_consistency": 0.20,
    "background_consistency": 0.12,
    "temporal_flickering": 0.18,
    "motion_smoothness": 0.15,
    "dynamic_degree": 0.10,
    "aesthetic_quality": 0.12,
    "imaging_quality": 0.13,
}

VLM_WEIGHTS = {
    "prompt_and_camera_adherence": 0.30,
    "physics_and_commonsense": 0.25,
    "human_anatomy_and_clothing": 0.25,
    "multi_object_and_spatial_order": 0.20,
}

DIRECTOR_WEIGHTS = {
    "narrative_and_acting": 0.25,
    "identity_and_continuity": 0.25,
    "cinematography_and_lighting": 0.20,
    "physics_and_anatomy": 0.20,
    "audio_sync_and_pacing": 0.10,
}


def normalize_to_100(value: float, max_scale: float = 100.0) -> float:
    if max_scale == 1.0:
        return max(0.0, min(100.0, value * 100.0))
    if max_scale == 5.0:
        return max(0.0, min(100.0, ((value - 1.0) / 4.0) * 100.0))
    return max(0.0, min(100.0, value))


def weighted_average(scores: Dict[str, float], weights: Dict[str, float], scale: float) -> Tuple[float, Dict[str, float]]:
    total_w = 0.0
    acc = 0.0
    normalized: Dict[str, float] = {}
    for k, w in weights.items():
        if k in scores and scores[k] is not None:
            v = normalize_to_100(float(scores[k]), scale)
            normalized[k] = round(v, 2)
            acc += v * w
            total_w += w
    return (round(acc / total_w, 2) if total_w > 0 else 0.0), normalized


def check_veto_gates(entry: Dict[str, Any]) -> List[Dict[str, str]]:
    vetoes: List[Dict[str, str]] = []
    director = entry.get("director_1_to_5", {})
    meta = entry.get("diagnostics", {})

    if director.get("identity_and_continuity", 5.0) < 2.0 or (
        meta.get("arcface_cosine") is not None and float(meta["arcface_cosine"]) < 0.45
    ):
        vetoes.append({
            "gate": "veto_face_drift",
            "reason": "Severe character identity drift or face corruption",
            "recommended_fix": "Lock character via PuLID/ConsisID/Kling Elements or reduce motion intensity; re-anchor keyframe.",
        })

    if director.get("physics_and_anatomy", 5.0) < 2.0:
        vetoes.append({
            "gate": "veto_anatomy_or_physics",
            "reason": "Severe anatomy distortion (extra fingers/limbs) or gravity/clipping violation",
            "recommended_fix": "Use 3D greybox/OpenPose ControlNet pass or simplify hand-object interaction in prompt.",
        })

    if meta.get("dialogue_present") and meta.get("lipsync_av_offset_ms") is not None:
        if float(meta["lipsync_av_offset_ms"]) > 120.0:
            vetoes.append({
                "gate": "veto_lipsync_drift",
                "reason": f"Audio-visual lip-sync offset {meta['lipsync_av_offset_ms']}ms exceeds 120ms threshold",
                "recommended_fix": "Transcode clip to 25fps and run LatentSync 1.5 or InfiniteTalk lip-sync pass.",
            })

    return vetoes


def classify_grade(score: float, vetoes: List[Dict[str, str]]) -> str:
    if vetoes or score < 65.0:
        return "F_REJECT_REROLL"
    if score >= 85.0:
        return "S_COMMERCIAL_HERO"
    if score >= 75.0:
        return "A_SHORT_DRAMA_PASS"
    return "B_SOCIAL_DRAFT"


def evaluate_entry(entry: Dict[str, Any]) -> Dict[str, Any]:
    obj_scale = float(entry.get("objective_scale", 100.0))
    vlm_scale = float(entry.get("vlm_scale", 100.0))

    obj_score, obj_norm = weighted_average(entry.get("objective_metrics", {}), OBJECTIVE_WEIGHTS, obj_scale)
    vlm_score, vlm_norm = weighted_average(entry.get("vlm_scores", {}), VLM_WEIGHTS, vlm_scale)
    dir_score, dir_norm = weighted_average(entry.get("director_1_to_5", {}), DIRECTOR_WEIGHTS, 5.0)

    composite = round(
        obj_score * LAYER_WEIGHTS["objective"]
        + vlm_score * LAYER_WEIGHTS["vlm"]
        + dir_score * LAYER_WEIGHTS["director"],
        2,
    )
    vetoes = check_veto_gates(entry)
    grade = classify_grade(composite, vetoes)

    # Identify weakest dimensions (<70) for diagnostics
    weak_dims = []
    for layer_name, dmap in [("objective", obj_norm), ("vlm", vlm_norm), ("director", dir_norm)]:
        for k, v in dmap.items():
            if v < 70.0:
                weak_dims.append({"layer": layer_name, "dimension": k, "score": v})
    weak_dims.sort(key=lambda x: x["score"])

    return {
        "model": entry.get("model", "unknown"),
        "shot_id": entry.get("shot_id", "shot_001"),
        "composite_score": composite,
        "grade": grade,
        "passed_production_gate": grade in ("S_COMMERCIAL_HERO", "A_SHORT_DRAMA_PASS"),
        "layer_scores": {
            "objective_35pct": obj_score,
            "vlm_25pct": vlm_score,
            "director_40pct": dir_score,
        },
        "radar_dimensions": {
            "objective": obj_norm,
            "vlm": vlm_norm,
            "director": dir_norm,
        },
        "veto_triggers": vetoes,
        "weakest_dimensions": weak_dims[:5],
    }


def run_evaluation(payload: Dict[str, Any]) -> Dict[str, Any]:
    entries = payload.get("evaluations", [])
    results = [evaluate_entry(e) for e in entries]
    results.sort(key=lambda r: (0 if r["veto_triggers"] else 1, r["composite_score"]), reverse=True)

    # Aggregate model leaderboard
    by_model: Dict[str, List[Dict[str, Any]]] = {}
    for r in results:
        by_model.setdefault(r["model"], []).append(r)

    leaderboard = []
    for model, rows in by_model.items():
        avg_score = round(sum(r["composite_score"] for r in rows) / len(rows), 2)
        pass_rate = round(sum(1 for r in rows if r["passed_production_gate"]) / len(rows) * 100.0, 1)
        veto_count = sum(len(r["veto_triggers"]) for r in rows)
        leaderboard.append({
            "model": model,
            "samples": len(rows),
            "avg_composite_score": avg_score,
            "production_pass_rate_pct": pass_rate,
            "total_vetoes": veto_count,
        })
    leaderboard.sort(key=lambda x: x["avg_composite_score"], reverse=True)

    return {
        "standard": "FrameWeave FW-VES v1.0",
        "total_evaluated": len(results),
        "model_leaderboard": leaderboard,
        "shot_reports": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="FrameWeave AI Video Evaluation Scorer (FW-VES v1.0)")
    parser.add_argument("--input", help="Path to evaluation input JSON file")
    parser.add_argument("--output", help="Optional path to write JSON report")
    parser.add_argument("--self-test", action="store_true", help="Run built-in self-test")
    args = parser.parse_args()

    if args.self_test:
        sample = {
            "evaluations": [
                {
                    "model": "Veo3",
                    "shot_id": "test_01",
                    "objective_metrics": {
                        "subject_consistency": 94.5, "background_consistency": 95.2,
                        "temporal_flickering": 97.1, "motion_smoothness": 96.4,
                        "dynamic_degree": 72.0, "aesthetic_quality": 68.5, "imaging_quality": 71.2
                    },
                    "vlm_scores": {
                        "prompt_and_camera_adherence": 91.0, "physics_and_commonsense": 88.0,
                        "human_anatomy_and_clothing": 86.0, "multi_object_and_spatial_order": 85.0
                    },
                    "director_1_to_5": {
                        "narrative_and_acting": 4.5, "identity_and_continuity": 4.5,
                        "cinematography_and_lighting": 4.8, "physics_and_anatomy": 4.2, "audio_sync_and_pacing": 4.6
                    },
                    "diagnostics": {"arcface_cosine": 0.78, "dialogue_present": True, "lipsync_av_offset_ms": 45}
                },
                {
                    "model": "DraftModel_VetoCase",
                    "shot_id": "test_02",
                    "objective_metrics": {
                        "subject_consistency": 89.0, "background_consistency": 90.0,
                        "temporal_flickering": 92.0, "motion_smoothness": 91.0,
                        "dynamic_degree": 65.0, "aesthetic_quality": 66.0, "imaging_quality": 68.0
                    },
                    "vlm_scores": {
                        "prompt_and_camera_adherence": 75.0, "physics_and_commonsense": 55.0,
                        "human_anatomy_and_clothing": 50.0, "multi_object_and_spatial_order": 70.0
                    },
                    "director_1_to_5": {
                        "narrative_and_acting": 3.0, "identity_and_continuity": 1.5,
                        "cinematography_and_lighting": 3.5, "physics_and_anatomy": 1.8, "audio_sync_and_pacing": 2.5
                    },
                    "diagnostics": {"arcface_cosine": 0.39, "dialogue_present": True, "lipsync_av_offset_ms": 190}
                }
            ]
        }
        report = run_evaluation(sample)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    if not args.input:
        parser.error("Provide --input <file.json> or --self-test")

    with open(args.input, "r", encoding="utf-8") as f:
        payload = json.load(f)
    report = run_evaluation(payload)
    out_text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out_text)
    else:
        print(out_text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
