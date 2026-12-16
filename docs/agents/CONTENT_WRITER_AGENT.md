# Content Writer Agent

Phase 01 — Implemented (v2)

## Scope
Only Content Writer Agent. No other specialized agents.

## Status
- IMPLEMENTED: agent, planner, generator, editor, quality_checker, schemas, tests
- SCAFFOLDED: integrations (github/drive/sheets/telegram placeholders exist but not connected)
- NOT IMPLEMENTED: Research, Verification, PYQ, Diagram, PDF, Quality Auditor, Telegram

## Usage
```python
from agents.content_writer_agent.agent import ContentWriterAgent
from agents.content_writer_agent.schemas.input_schema import ContentWriterInput
agent = ContentWriterAgent()
out = agent.run(ContentWriterInput(topic="Soil Erosion"))
```

## Quality Rules Enforced
- Exactly 10 revision points (FAIL if not)
- MCQ must have 4 options (FAIL if not)
- No meta / links inside (WARNING)
- Bilingual mode: Devanagari headings + English technical
- Brand palette: #14512F / #C89F2A
