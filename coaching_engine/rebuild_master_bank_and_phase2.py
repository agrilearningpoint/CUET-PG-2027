#!/usr/bin/env python3
"""
Rebuilds content/master_question_bank.json from all 90 Phase 1 tests (Days 1-30 = 1,950 Qs)
and compiles all 20 Phase 2 Mega Revision tests (Days 31-40: 19x100Q + 1x50Q = 1,950 Qs)
along with their Bilingual (EN + Hindi) Offline HTML CBT files.
"""

import json
import os
import sys

REPO = "/working_dir/c_33526198ad4667e6/CUET-PG-2027"
sys.path.insert(0, os.path.join(REPO, "coaching_engine"))
from html_cbt_generator import generate_bilingual_cbt_html
from mcq_quality_gate import audit_mcq_set
from batch_runner import balance_answer_positions

TESTS_DIR = os.path.join(REPO, "content", "tests")
HTML_DIR = os.path.join(REPO, "content", "html")
BANK_PATH = os.path.join(REPO, "content", "master_question_bank.json")
SCHED_PATH = os.path.join(REPO, "schedule", "58_day_master_schedule.json")


def main():
    with open(SCHED_PATH, "r", encoding="utf-8") as f:
        sched = json.load(f)
    day_map = {d["day"]: d for d in sched["days"]}

    bank_qs = []
    qid = 1
    missing = []
    for day in range(1, 31):
        for slot in ("test1", "test2", "test3"):
            slug = f"day{day:02d}_{slot}"
            p = os.path.join(TESTS_DIR, f"{slug}.json")
            if not os.path.exists(p):
                missing.append(slug)
                continue
            with open(p, "r", encoding="utf-8") as f:
                data = json.load(f)
            qs = data["questions"]
            ok, issues = audit_mcq_set(qs, slug)
            if not ok:
                raise SystemExit(f"Phase 1 audit failed on {slug}: {issues[:5]}")
            for item in qs:
                bank_qs.append({
                    "q_id": f"AQW-D{day:02d}-{qid:04d}",
                    "day": day,
                    "phase": "Phase 1: Core Syllabus",
                    "test_slot": slug,
                    "note_id": data.get("note_id", ""),
                    "title": data.get("title", ""),
                    "source_type": item.get("source_type", "PDF"),
                    "s": "A",
                    "qe": item["qe"],
                    "qh": item["qh"],
                    "oe": item["oe"],
                    "oh": item["oh"],
                    "a": item["a"],
                    "ee": item["ee"],
                    "eh": item["eh"],
                })
                qid += 1

    if missing:
        raise SystemExit(f"Missing Phase 1 test JSONs ({len(missing)}): {missing[:10]}")

    with open(BANK_PATH, "w", encoding="utf-8") as f:
        json.dump({"total_questions": len(bank_qs), "questions": bank_qs}, f, indent=2, ensure_ascii=False)
    print(f"REBUILT master_question_bank.json -> {len(bank_qs)} audited bilingual Qs (90 Phase 1 tests)")

    # Build Phase 2: Days 31-40 (20 Mega Revision HTML CBT files)
    cursor = 0
    built_p2 = 0
    for day in range(31, 41):
        rev_num = day - 30
        for idx, slot in enumerate(("mega1", "mega2")):
            letter = "A" if idx == 0 else "B"
            chunk_size = 50 if (day == 40 and idx == 1) else 100
            chunk = bank_qs[cursor : cursor + chunk_size]
            if not chunk:
                raise SystemExit(f"Empty chunk at Day {day} {slot}")
            q_start = cursor + 1
            q_end = cursor + len(chunk)
            cursor += len(chunk)

            notes_covered = []
            for item in chunk:
                nid = item.get("note_id", "")
                if nid and nid not in notes_covered:
                    notes_covered.append(nid)
            days_covered = sorted({item["day"] for item in chunk})
            day_range = f"Days {days_covered[0]}-{days_covered[-1]}" if len(days_covered) > 1 else f"Day {days_covered[0]}"

            qs_bal = balance_answer_positions(chunk)
            slug = f"day{day:02d}_{slot}"
            ok, issues = audit_mcq_set(qs_bal, slug)
            if not ok:
                raise SystemExit(f"Phase 2 audit failed on {slug}: {issues[:5]}")

            dur = 2700 if len(qs_bal) == 50 else 5400
            mins = dur // 60
            title = f"Mega Revision Set {rev_num}{letter} ({len(qs_bal)} Qs | Q#{q_start}-Q#{q_end})"
            summary = (
                f"{len(qs_bal)} Bilingual (English + Hindi) IBPS AFO / CUET PG SCQP01 Revision MCQs "
                f"(Master Bank Q#{q_start} to Q#{q_end}) covering {day_range} ({', '.join(notes_covered[:6])}). "
                f"Duration: {mins} Minutes | Official +4 / -1 Marking | Instant Scorecard & Bilingual Explanations."
            )
            payload = {
                "slug": slug,
                "title": title,
                "day": day,
                "phase": "Phase 2: Master Bank Revision",
                "note_id": f"Rev-{rev_num}{letter}",
                "duration_seconds": dur,
                "contents_summary": summary,
                "questions": qs_bal,
            }
            tjson = os.path.join(TESTS_DIR, f"{slug}.json")
            thtml = os.path.join(HTML_DIR, f"{slug}.html")
            with open(tjson, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
            generate_bilingual_cbt_html(title=title, questions=qs_bal, duration_seconds=dur, output_path=thtml)
            built_p2 += 1
            print(f"BUILT {slug}: {len(qs_bal)} Qs (Q#{q_start}-Q#{q_end}) -> {os.path.getsize(thtml):,} bytes | PASS=True")

    print(f"PHASE 2 COMPLETE: {built_p2} Mega Revision JSONs & Bilingual HTML CBTs ({cursor} total Qs)")


if __name__ == "__main__":
    main()
