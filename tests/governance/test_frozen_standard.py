import hashlib
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MD_PATH = REPO_ROOT / "docs" / "notes" / "UNIVERSAL_NOTES_STANDARD.md"
JSON_PATH = REPO_ROOT / "docs" / "notes" / "universal_notes_standard.json"
AMENDMENT_PATH = REPO_ROOT / "docs" / "notes" / "PROPOSED_UNIVERSAL_STANDARD_AMENDMENT_V1.1.md"

EXPECTED_MD_BYTES = 3967
EXPECTED_MD_SHA256 = "e27c2a7d1cd9e0c534e972c7eb60b30731cf33593947a00ed50cf59c66d5c10c"
EXPECTED_JSON_BYTES = 1377
EXPECTED_JSON_SHA256 = "49f254298807f6958f8cdbf6538ca87b5c18a82543b384d6c89a0dc3b76e54ef"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_frozen_standard_markdown_matches_drive_verbatim():
    assert MD_PATH.exists(), "UNIVERSAL_NOTES_STANDARD.md missing"
    data = MD_PATH.read_bytes()
    assert len(data) == EXPECTED_MD_BYTES
    assert _sha256(MD_PATH) == EXPECTED_MD_SHA256
    assert "UNS-CUET-AGRI-2027-V1.0" in data.decode("utf-8")


def test_frozen_standard_json_matches_drive_verbatim():
    assert JSON_PATH.exists(), "universal_notes_standard.json missing"
    data = JSON_PATH.read_bytes()
    assert len(data) == EXPECTED_JSON_BYTES
    assert _sha256(JSON_PATH) == EXPECTED_JSON_SHA256
    parsed = json.loads(data.decode("utf-8"))
    assert parsed["standard_id"] == "UNS-CUET-AGRI-2027-V1.0"
    assert parsed["version"] == "V1.0"


def test_v1_1_amendment_is_proposal_only():
    assert AMENDMENT_PATH.exists(), "Proposed V1.1 amendment missing"
    text = AMENDMENT_PATH.read_text(encoding="utf-8")
    assert "PROPOSAL_ONLY" in text
    assert "NOT_APPROVED" in text
