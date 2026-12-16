# Content Writer Agent — v2

## Purpose
Produces exam-level deep notes (10 sections, 5 MCQ, 10 revision points, bilingual Hindi + English) for CUET PG Agriculture 2027.

## Architecture
- `agent.py` — orchestrator (plan → generate → edit → quality)
- `planner.py` — section planning based on topic
- `generator.py` — content generation (mock provider by default; provider-independent)
- `editor.py` — bilingual formatting, term preservation
- `quality_checker.py` — deterministic checks (10 revisions, 4 options per MCQ, no links)
- `schemas/` — Pydantic contracts
- `prompts/` — v2 rules (system, planning, generation, editing)

## Installation
```bash
pip install -r requirements.txt  # pydantic, pytest
```

## Input Example
```json
{"topic":"Soil Erosion","exam":"CUET PG Agriculture 2027","language":"bilingual","expected_mcq_count":5}
```

## Output
Validated `ContentWriterOutput` (JSON / Markdown). Supports `study_chapter`, `revision_sheet`, `mock_test`.

## Testing
```bash
pytest tests/agents/content_writer_agent/ -v
```

## Limitations
- Mock provider only (no live LLM integration implemented in Phase 1)
- No PDF generation in this agent (pdf_engine handles downstream)
- PYQ records require manual verification; labeled `unverified` by default

## Brand
Agri Quiz World · By Satyam Sir & Team · #14512F / #C89F2A
