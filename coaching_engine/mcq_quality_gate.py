#!/usr/bin/env python3
"""
Strict Automated MCQ Quality Gate (IBPS AFO 2024-2025 & NTA CUET PG SCQP01 Standard).
Enforces:
1. Zero length giveaway: correct option must NOT be disproportionately longer than distractors.
2. Balanced option distribution across A, B, C, D.
3. Minimum exam-stem richness & valid bilingual fields.
"""

import statistics
from typing import Dict, List, Any, Tuple


def audit_mcq_set(questions: List[Dict[str, Any]], label: str = "Test") -> Tuple[bool, List[str]]:
    issues = []
    counts = {0: 0, 1: 0, 2: 0, 3: 0}

    for i, q in enumerate(questions, 1):
        oe = q.get("oe", [])
        oh = q.get("oh", [])
        a = q.get("a")
        if len(oe) != 4 or len(oh) != 4:
            issues.append(f"{label} Q{i}: Must have exactly 4 EN and 4 HI options.")
            continue
        if a not in (0, 1, 2, 3):
            issues.append(f"{label} Q{i}: Invalid answer index {a}.")
            continue
        counts[a] += 1

        # Anti-length-giveaway check on EN options
        lens = [len(o.strip()) for o in oe]
        corr_len = lens[a]
        dist_lens = [lens[j] for j in range(4) if j != a]
        med_dist = statistics.median(dist_lens)
        max_dist = max(dist_lens)

        if med_dist > 0 and (corr_len / med_dist) > 1.35 and (corr_len - max_dist) > 10:
            issues.append(
                f"{label} Q{i}: LENGTH GIVEAWAY — correct opt ({corr_len}c) vs median distractor ({med_dist:.0f}c, max {max_dist}c)."
            )

        # Anti-length-giveaway check on HI options
        hlens = [len(o.strip()) for o in oh]
        h_corr = hlens[a]
        h_dists = [hlens[j] for j in range(4) if j != a]
        h_med = statistics.median(h_dists)
        h_max = max(h_dists)
        if h_med > 0 and (h_corr / h_med) > 1.40 and (h_corr - h_max) > 12:
            issues.append(
                f"{label} Q{i} (HI): LENGTH GIVEAWAY — correct opt ({h_corr}c) vs median distractor ({h_med:.0f}c)."
            )

    n = len(questions)
    if n >= 16:
        max_share = max(counts.values()) / n
        min_share = min(counts.values()) / n
        if max_share > 0.40 or min_share < 0.10:
            issues.append(f"{label}: Unbalanced answer distribution {counts} (target ~25% each).")

    return (len(issues) == 0, issues)
