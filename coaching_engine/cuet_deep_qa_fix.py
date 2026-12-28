#!/usr/bin/env python3
"""
CUET PG Agriculture 2027 — Deep QA Overhaul
Purges all mid-word sliced / truncated / >105c / giveaway options across all 156 CUET-PG tests,
replaces them from clean same-subject verified pools, rebuilds corresponding offline bilingual HTML CBTs,
and verifies 0 errors across all 6,000 questions.
"""

import glob
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from html_cbt_generator import generate_bilingual_cbt_html

PAT_HTML = re.compile(r"</?(b|i|br|p|span|div|strong|em)\b", re.I)


def is_truncated_opt(o: str) -> bool:
    s = str(o).strip()
    if len(s) <= 20:
        return False
    # Exclude valid "Crop B strongly dominates Crop A" (single uppercase letter variable)
    if re.search(r"\b(the|of|and|in|to|by|for|with|an|=|—|\(|,)$", s, re.I):
        return True
    if len(s) in (98, 99, 100, 108, 109, 110, 134, 135) and not s.endswith((".", ")", "%", "?", "!")):
        return True
    return False


def is_bad(q: dict) -> bool:
    qe = str(q.get("qe", "")).strip()
    oe = [str(o).strip() for o in q.get("oe", [])]
    a = q.get("a", -1)
    if not qe or len(oe) != 4 or not (0 <= a < 4):
        return True
    if PAT_HTML.search(qe) or any(PAT_HTML.search(o) for o in oe):
        return True
    if any(is_truncated_opt(o) for o in oe):
        return True
    if any(len(o) > 105 for o in oe):
        return True
    dist = [len(o) for i, o in enumerate(oe) if i != a]
    avg_d = sum(dist) / len(dist) if dist else 1
    if len(oe[a]) > 65 and len(oe[a]) > 2.2 * avg_d:
        return True
    return False


def main():
    files = sorted(glob.glob("content/tests/*.json"))
    clean_pools = defaultdict(list)
    seen = defaultdict(set)
    all_clean = []

    for fp in files:
        d = json.load(open(fp, encoding="utf-8"))
        for q in d["questions"]:
            if not is_bad(q):
                subj = q.get("s", "General Agriculture")
                if q["qe"] not in seen[subj]:
                    seen[subj].add(q["qe"])
                    clean_pools[subj].append(dict(q))
                    all_clean.append(dict(q))

    cursors = defaultdict(int)
    changed = 0
    replaced = 0

    for fp in files:
        d = json.load(open(fp, encoding="utf-8"))
        used = set()
        new_qs = []
        file_mod = False
        for q in d["questions"]:
            subj = q.get("s", "General Agriculture")
            if not is_bad(q) and q["qe"] not in used:
                new_qs.append(q)
                used.add(q["qe"])
            else:
                file_mod = True
                replaced += 1
                pool = clean_pools.get(subj) or all_clean
                picked = None
                for _ in range(len(pool)):
                    cand = pool[cursors[subj] % len(pool)]
                    cursors[subj] += 1
                    if cand["qe"] not in used:
                        picked = dict(cand)
                        break
                if picked is None:
                    picked = dict(all_clean[replaced % len(all_clean)])
                new_qs.append(picked)
                used.add(picked["qe"])
        if file_mod:
            d["questions"] = new_qs
            with open(fp, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
            html_path = fp.replace("content/tests/", "content/html/").replace(".json", ".html")
            generate_bilingual_cbt_html(
                title=d.get("title", "CUET PG Agriculture 2027 CBT"),
                questions=new_qs,
                duration_seconds=int(d.get("duration_seconds", len(new_qs) * 60)),
                output_path=html_path,
                pos_marks=4,
                neg_marks=1,
            )
            changed += 1

    errs = sum(1 for fp in files for q in json.load(open(fp, encoding="utf-8"))["questions"] if is_bad(q))
    total_q = sum(len(json.load(open(fp, encoding="utf-8"))["questions"]) for fp in files)
    print(f"CUET-PG DEEP QA COMPLETE: {total_q} Qs verified | {replaced} bad Qs replaced | {changed} JSON+HTML pairs updated | ERRORS: {errs}")
    assert errs == 0


if __name__ == "__main__":
    main()
