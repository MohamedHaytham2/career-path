"""Rank roles against a set of skills, and score the ranking on the hand-written set."""
from __future__ import annotations

import json
import math

from kb import ROLES, SKILLS
from profiles import EVAL


def score_roles(skills):
    """Cosine similarity between the person's skills and each role's weights,
    plus a small bonus for the skills the role is actually hired for."""
    picked = {s for s in skills if s in SKILLS}
    rows = []
    for key, (label, weights) in ROLES.items():
        dot = sum(weights.get(s, 0) for s in picked)
        if not dot:
            wants = [s for s, w in sorted(weights.items(), key=lambda kv: -kv[1]) if w >= 2]
            rows.append({"key": key, "label": label, "score": 0.0, "core": 0, "missing": wants[:3]})
            continue
        norm_p = math.sqrt(len(picked))
        norm_r = math.sqrt(sum(w * w for w in weights.values()))
        cosine = dot / (norm_p * norm_r) if norm_p and norm_r else 0.0
        core_hit = sum(1 for s, w in weights.items() if w == 3 and s in picked)
        core_total = sum(1 for w in weights.values() if w == 3)
        coverage = core_hit / core_total if core_total else 0.0
        missing = [s for s, w in sorted(weights.items(), key=lambda kv: -kv[1]) if w >= 2 and s not in picked]
        rows.append({
            "key": key,
            "label": label,
            "score": round(100 * (0.65 * cosine + 0.35 * coverage), 1),
            "core": core_hit,
            "missing": missing[:3],
        })
    rows.sort(key=lambda r: (-r["score"], -r["core"], r["key"]))
    return rows


def evaluate():
    hits1 = hits3 = 0
    misses = []
    for skills, expected in EVAL:
        ranked = [r["key"] for r in score_roles(skills)]
        if ranked and ranked[0] == expected:
            hits1 += 1
        if expected in ranked[:3]:
            hits3 += 1
        else:
            misses.append({"skills": skills, "expected": expected, "got": ranked[:3]})
    total = len(EVAL)
    return {
        "profiles": total,
        "top1": hits1,
        "top1_pct": round(100 * hits1 / total, 1),
        "top3": hits3,
        "top3_pct": round(100 * hits3 / total, 1),
        "roles": len(ROLES),
        "skills": len(SKILLS),
        "misses": misses,
    }


if __name__ == "__main__":
    result = evaluate()
    with open("results.json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=2)
    print(json.dumps(result, ensure_ascii=False, indent=2))
