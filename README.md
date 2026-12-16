# Agri Quiz World — Content Engine

**Brand:** Agri Quiz World — By Satyam Sir & Team  
**Tagline:** Deep Exam Notes · Premium Coaching Format · CUET PG 2027  
**Primary:** #14512F · **Accent:** #C89F2A · **Background:** #FFFDF6

## What this system does

A multi-agent educational publishing pipeline for agriculture exam notes (CUET PG, ICAR, state PSC). Each topic passes through:

Topic Input → Research → Fact Verification → Content Writing (v2 agent) → Exam Analysis → Diagram (SVG) → Hindi Editing → PDF Generation → Quality Audit → Human Approval → Google Drive Storage → Google Sheets Tracking → Telegram Publishing.

## Architecture

- **GitHub:** Central codebase, agent prompts, schemas, pipelines, CI.
- **Google Drive:** PDF storage, approved student materials, diagrams.
- **Google Sheets:** Structured database (topic ID, status, drive file ID, batch #).
- **Telegram:** Student delivery channel, batch announcements, revision distributions.

## Repository Structure

See `docs/ARCHITECTURE.md`. Key folders: `agents/`, `core/`, `integrations/`, `pdf_engine/`, `workflows/`, `tests/`.

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# Configure .env (see .env.example) — NEVER commit secrets
```

## Security Rules

- No PAT / bot token / service key in source or git history.
- `.gitignore` excludes `.env`, secrets, PDF artifacts, `__pycache__`.
- Secret scanning before commits (see `core/security/`).
- Human approval required before external publication.

## Agent Development Sequence

1. Content Writer Agent (`agents/content_writer_agent/`) — IMPLEMENTED (v2 prompt)
2. Research Agent (scaffolded)
3. Fact Verification Agent (scaffolded)
4. Exam Analyst Agent (scaffolded)
5. Diagram Agent (scaffolded)
6. Hindi Editor Agent (scaffolded)
7. PDF Designer Agent (scaffolded)
8. Quality Auditor Agent (scaffolded)

Status key: PLANNED → SCAFFOLDED → IMPLEMENTED → TESTED → APPROVED

## License

Private — Satyam Sir & Team. See LICENSE.
