import re
from pathlib import Path
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]

SECRET_PATTERNS = [
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z\-_]{35}"),
    re.compile(r"gsk_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def test_hygiene_files_exist():
    for rel in (".gitignore", "requirements.txt", "pyproject.toml", ".github/workflows/ci.yml"):
        assert (REPO_ROOT / rel).exists(), f"Missing hygiene file: {rel}"


def test_ci_workflow_is_valid_yaml():
    ci_path = REPO_ROOT / ".github" / "workflows" / "ci.yml"
    data = yaml.safe_load(ci_path.read_text(encoding="utf-8"))
    assert isinstance(data, dict)
    assert "jobs" in data
    assert "test" in data["jobs"]
    steps = data["jobs"]["test"]["steps"]
    assert any("pytest" in str(s.get("run", "")) for s in steps)


def test_no_hardcoded_secrets_in_repository():
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in (".git", "__pycache__", ".pytest_cache") for part in path.parts):
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            assert not pat.search(content), f"Potential secret pattern matched in {path}"
