#!/usr/bin/env python3
"""
Reusable runner for saving, auditing (IBPS AFO Quality Gate), generating Bilingual HTML CBT files,
and appending questions to master_question_bank.json.
"""

import json
import os
import sys

REPO = "/working_dir/c_33526198ad4667e6/CUET-PG-2027"
sys.path.insert(0, os.path.join(REPO, "coaching_engine"))
from html_cbt_generator import generate_bilingual_cbt_html
from mcq_quality_gate import audit_mcq_set

TESTS_DIR = os.path.join(REPO, "content", "tests")
HTML_DIR = os.path.join(REPO, "content", "html")
BANK_PATH = os.path.join(REPO, "content", "master_question_bank.json")
os.makedirs(TESTS_DIR, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)


def q(src, qe, qh, oe, oh, a, ee, eh):
    return {"s": "A", "source_type": src, "qe": qe, "qh": qh, "oe": oe, "oh": oh, "a": a, "ee": ee, "eh": eh}


def balance_answer_positions(qs):
    balanced = []
    for i, item in enumerate(qs):
        qcopy = dict(item)
        oe, oh = list(qcopy["oe"]), list(qcopy["oh"])
        old_a, target_a = qcopy["a"], i % 4
        if old_a != target_a:
            oe[old_a], oe[target_a] = oe[target_a], oe[old_a]
            oh[old_a], oh[target_a] = oh[target_a], oh[old_a]
            qcopy["oe"], qcopy["oh"], qcopy["a"] = oe, oh, target_a
        balanced.append(qcopy)
    return balanced


def build_and_register_day(day: int, subject: str, phase: str, packages: list, update_bank: bool = True):
    """
    packages: list of tuples (slug, title, note_id, qs, duration_sec, contents_summary)
    """
    for slug, title, note_id, qs, dur, summary in packages:
        qs_bal = balance_answer_positions(qs)
        ok, issues = audit_mcq_set(qs_bal, slug)
        dist = {k: sum(1 for x in qs_bal if x["a"] == k) for k in range(4)}
        print(f"AUDIT {slug} ({len(qs_bal)} Qs) | Dist={dist} | PASS={ok}")
        if not ok:
            for iss in issues:
                print("  ISSUE:", iss)
            raise SystemExit(f"Quality gate failed on {slug}")

        tjson = os.path.join(TESTS_DIR, f"{slug}.json")
        thtml = os.path.join(HTML_DIR, f"{slug}.html")
        payload = {
            "slug": slug,
            "title": title,
            "day": day,
            "phase": phase,
            "note_id": note_id,
            "duration_seconds": dur,
            "contents_summary": summary,
            "questions": qs_bal,
        }
        with open(tjson, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
        generate_bilingual_cbt_html(title=title, questions=qs_bal, duration_seconds=dur, output_path=thtml)
        print(f"BUILT {slug}: {len(qs_bal)} Qs -> {os.path.getsize(thtml):,} bytes")

    if not update_bank:
        return

    if os.path.exists(BANK_PATH):
        with open(BANK_PATH, "r", encoding="utf-8") as f:
            bank = json.load(f)
        existing = [x for x in bank["questions"] if x["day"] != day]
    else:
        existing = []

    qid = len(existing) + 1
    for slug, _, note_id, qs, _, _ in packages:
        qs_bal = balance_answer_positions(qs)
        for item in qs_bal:
            existing.append({
                "q_id": f"AQW-D{day:02d}-{qid:04d}",
                "day": day,
                "phase": phase,
                "test_slot": slug,
                "note_id": note_id,
                "subject": subject,
                "source_type": item["source_type"],
                "qe": item["qe"], "qh": item["qh"],
                "oe": item["oe"], "oh": item["oh"],
                "a": item["a"], "ee": item["ee"], "eh": item["eh"],
            })
            qid += 1

    with open(BANK_PATH, "w", encoding="utf-8") as f:
        json.dump({"total_questions": len(existing), "questions": existing}, f, indent=2, ensure_ascii=False)
    print(f"UPDATED master_question_bank.json -> {len(existing)} total Qs")
