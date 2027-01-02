#!/usr/bin/env python3
"""
FrameWeave Human Blind-Test Arena Calculator (Online Elo + MLE Bradley-Terry with 95% Bootstrap CI)
Zero-dependency Python 3 CLI for ranking AI video generation models from A/B blind human evaluations.
"""

import argparse
import json
import math
import random
import sys
from typing import Any, Dict, List, Tuple


def compute_online_elo(
    battles: List[Dict[str, str]],
    initial_rating: float = 1000.0,
    k_factor: float = 16.0,
) -> Dict[str, float]:
    ratings: Dict[str, float] = {}
    for b in battles:
        ma, mb, winner = b["model_a"], b["model_b"], b["winner"]
        ra = ratings.setdefault(ma, initial_rating)
        rb = ratings.setdefault(mb, initial_rating)
        ea = 1.0 / (1.0 + 10.0 ** ((rb - ra) / 400.0))
        eb = 1.0 - ea
        if winner == "model_a":
            sa, sb = 1.0, 0.0
        elif winner == "model_b":
            sa, sb = 0.0, 1.0
        else:
            sa, sb = 0.5, 0.5
        ratings[ma] = ra + k_factor * (sa - ea)
        ratings[mb] = rb + k_factor * (sb - eb)
    return {m: round(r, 2) for m, r in ratings.items()}


def fit_bradley_terry(
    battles: List[Dict[str, str]],
    base_rating: float = 1000.0,
    scale: float = 400.0,
    max_iter: int = 200,
    tol: float = 1e-6,
) -> Dict[str, float]:
    """Minorization-Maximization (MM) MLE solver for Bradley-Terry ratings on Elo scale."""
    models = sorted(set(b["model_a"] for b in battles) | set(b["model_b"] for b in battles))
    idx = {m: i for i, m in enumerate(models)}
    n = len(models)
    if n == 0:
        return {}

    wins = [0.0] * n
    # Pairwise match counts (with tiny Laplace smoothing 1e-3 to guarantee finite MLE even for undefeated models)
    matches = [[0.0] * n for _ in range(n)]
    for b in battles:
        i, j = idx[b["model_a"]], idx[b["model_b"]]
        if i == j:
            continue
        matches[i][j] += 1.0
        matches[j][i] += 1.0
        w = b["winner"]
        if w == "model_a":
            wins[i] += 1.0
        elif w == "model_b":
            wins[j] += 1.0
        else:
            wins[i] += 0.5
            wins[j] += 0.5

    eps = 1e-3
    p = [1.0] * n
    for _ in range(max_iter):
        new_p = [1.0] * n
        max_diff = 0.0
        for i in range(n):
            denom = 0.0
            for j in range(n):
                if i == j:
                    continue
                nij = matches[i][j] + eps
                denom += nij / (p[i] + p[j])
            new_p[i] = (wins[i] + 0.5 * eps * (n - 1)) / denom if denom > 0 else 1.0
        # Normalize geometric mean to 1.0
        log_mean = sum(math.log(max(x, 1e-12)) for x in new_p) / n
        norm = math.exp(log_mean)
        new_p = [x / norm for x in new_p]
        max_diff = max(abs(new_p[i] - p[i]) for i in range(n))
        p = new_p
        if max_diff < tol:
            break

    return {
        models[i]: round(base_rating + scale * math.log10(max(p[i], 1e-12)), 2)
        for i in range(n)
    }


def bootstrap_bt_ci(
    battles: List[Dict[str, str]],
    n_bootstrap: int = 200,
    seed: int = 42,
) -> Dict[str, Tuple[float, float]]:
    rng = random.Random(seed)
    n = len(battles)
    if n == 0:
        return {}
    samples: Dict[str, List[float]] = {}
    for _ in range(n_bootstrap):
        resampled = [battles[rng.randrange(n)] for _ in range(n)]
        bt = fit_bradley_terry(resampled, max_iter=80)
        for m, r in bt.items():
            samples.setdefault(m, []).append(r)
    ci: Dict[str, Tuple[float, float]] = {}
    for m, vals in samples.items():
        vals.sort()
        lo = vals[max(0, int(0.025 * len(vals)))]
        hi = vals[min(len(vals) - 1, int(0.975 * len(vals)))]
        ci[m] = (round(lo, 2), round(hi, 2))
    return ci


def analyze_arena(battles: List[Dict[str, str]], n_bootstrap: int = 200) -> Dict[str, Any]:
    elo = compute_online_elo(battles)
    bt = fit_bradley_terry(battles)
    ci = bootstrap_bt_ci(battles, n_bootstrap=n_bootstrap)

    stats: Dict[str, Dict[str, int]] = {}
    for b in battles:
        for m in (b["model_a"], b["model_b"]):
            stats.setdefault(m, {"battles": 0, "wins": 0, "ties": 0, "losses": 0})
        ma, mb, w = b["model_a"], b["model_b"], b["winner"]
        stats[ma]["battles"] += 1
        stats[mb]["battles"] += 1
        if w == "model_a":
            stats[ma]["wins"] += 1
            stats[mb]["losses"] += 1
        elif w == "model_b":
            stats[mb]["wins"] += 1
            stats[ma]["losses"] += 1
        else:
            stats[ma]["ties"] += 1
            stats[mb]["ties"] += 1

    leaderboard = []
    for m in bt:
        st = stats[m]
        lo, hi = ci.get(m, (bt[m], bt[m]))
        win_rate = round((st["wins"] + 0.5 * st["ties"]) / max(1, st["battles"]) * 100.0, 1)
        leaderboard.append({
            "model": m,
            "bt_rating": bt[m],
            "ci_95_low": lo,
            "ci_95_high": hi,
            "online_elo": elo[m],
            "battles": st["battles"],
            "win_rate_pct": win_rate,
            "record_W_T_L": f"{st['wins']}-{st['ties']}-{st['losses']}",
        })
    leaderboard.sort(key=lambda x: x["bt_rating"], reverse=True)
    for rank, row in enumerate(leaderboard, 1):
        row["rank"] = rank

    return {
        "methodology": "MLE Bradley-Terry (400-scale) + 95% Bootstrap CI + Online Elo (K=16)",
        "total_battles": len(battles),
        "bootstrap_rounds": n_bootstrap,
        "leaderboard": leaderboard,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="FrameWeave A/B Blind-Test Elo & Bradley-Terry Arena Calculator")
    parser.add_argument("--input", help="Path to JSON file containing {'battles': [{'model_a':..., 'model_b':..., 'winner': 'model_a'|'model_b'|'tie'}]}")
    parser.add_argument("--output", help="Optional output JSON report path")
    parser.add_argument("--bootstrap", type=int, default=200, help="Bootstrap rounds for 95% CI")
    parser.add_argument("--self-test", action="store_true", help="Run built-in self-test")
    args = parser.parse_args()

    if args.self_test:
        sample_battles = [
            {"model_a": "Veo3", "model_b": "Kling_2.1", "winner": "model_a"},
            {"model_a": "Veo3", "model_b": "Seedance_2.5", "winner": "tie"},
            {"model_a": "Kling_2.1", "model_b": "Wan_2.2_14B", "winner": "model_a"},
            {"model_a": "Seedance_2.5", "model_b": "Wan_2.2_14B", "winner": "model_a"},
            {"model_a": "Wan_2.2_14B", "model_b": "LTX_2.5", "winner": "model_a"},
            {"model_a": "Veo3", "model_b": "LTX_2.5", "winner": "model_a"},
            {"model_a": "Kling_2.1", "model_b": "Seedance_2.5", "winner": "model_b"},
            {"model_a": "Seedance_2.5", "model_b": "LTX_2.5", "winner": "model_a"},
            {"model_a": "Kling_2.1", "model_b": "LTX_2.5", "winner": "model_a"},
            {"model_a": "Veo3", "model_b": "Wan_2.2_14B", "winner": "model_a"},
        ]
        report = analyze_arena(sample_battles, n_bootstrap=100)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    if not args.input:
        parser.error("Provide --input <battles.json> or --self-test")
    payload = json.load(open(args.input, "r", encoding="utf-8"))
    battles = payload["battles"] if isinstance(payload, dict) else payload
    report = analyze_arena(battles, n_bootstrap=args.bootstrap)
    out = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        open(args.output, "w", encoding="utf-8").write(out)
    else:
        print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
