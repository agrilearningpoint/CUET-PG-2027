import csv
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = REPO_ROOT / "docs" / "notes" / "60_notes_master_index.csv"
JSON_PATH = REPO_ROOT / "docs" / "notes" / "60_notes_master_index.json"
SYLLABUS_PATH = REPO_ROOT / "docs" / "notes" / "official_syllabus_mapping.md"
DEFECT_PATH = REPO_ROOT / "docs" / "notes" / "N01-V7.1-DEFECT-REGISTER.md"


def test_master_index_csv_has_60_unique_sequential_records():
    assert CSV_PATH.exists()
    with CSV_PATH.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 60
    note_ids = [r["note_id"] for r in rows]
    assert note_ids == [f"N{i:02d}" for i in range(1, 61)]
    for r in rows:
        assert r["topic"].strip(), f"Empty topic for {r['note_id']}"
        assert r["subject"].strip(), f"Empty subject for {r['note_id']}"
        assert r["unit_code"].strip(), f"Empty unit_code for {r['note_id']}"
        assert r["pattern_2027_status"] == "AWAITING_OFFICIAL_CONFIRMATION"


def test_master_index_json_matches_csv_and_guardrails():
    assert JSON_PATH.exists()
    payload = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    assert payload["official_syllabus_code"] == "SCQP01"
    assert payload["2027_PATTERN_STATUS"] == "AWAITING_OFFICIAL_CONFIRMATION"
    assert payload["PREVIOUS_CYCLE_PATTERN"] == "HISTORICAL_REFERENCE_ONLY"
    assert payload["total_notes"] == 60
    assert len(payload["notes"]) == 60
    needs_review = {n["note_id"] for n in payload["notes"] if n["scope_review_status"] == "NEEDS_REVIEW"}
    assert {"N17", "N40", "N45", "N47"}.issubset(needs_review)


def test_syllabus_mapping_and_n01_defect_register_exist():
    assert SYLLABUS_PATH.exists()
    syllabus_text = SYLLABUS_PATH.read_text(encoding="utf-8")
    assert "2027_PATTERN_STATUS: AWAITING_OFFICIAL_CONFIRMATION" in syllabus_text
    assert "PREVIOUS_CYCLE_PATTERN: HISTORICAL_REFERENCE_ONLY" in syllabus_text

    assert DEFECT_PATH.exists()
    defect_text = DEFECT_PATH.read_text(encoding="utf-8")
    for defect_id in ("N01-D01", "N01-D02", "N01-D03", "N01-D04", "N01-D05"):
        assert defect_id in defect_text
