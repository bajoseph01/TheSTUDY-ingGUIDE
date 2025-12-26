# PROJECT RULES

## Repo Map
- `templates/`: canonical starting points; use `templates/chapter-engine.md` to spin up new chapter drafts.
- `manuscript/chapters/`: in-progress and polished chapter files (Markdown only) with stable filenames (`ch01.md`, etc.).
- `logs/`: session logs capturing what changed, why, and any follow-ups.
- `exports/`: rendered or published outputs. Treat as read-only artifacts; never hand-edit.

## File Rules
1. Draft chapters in Markdown (`.md`) only. Do not mix formats within `manuscript/chapters`.
2. Keep existing filenames stable (e.g., `ch01.md`, `ch02.md`). Introduce new chapters using the same numbering convention.
3. Never modify anything in `exports/`. If an export is outdated, regenerate instead of editing.

## Chapter Workflow
1. Start every chapter update by opening `templates/chapter-engine.md`.
2. Copy or apply the template structure to the target chapter file.
3. Customize content while preserving template headings and prompts as scaffolding.
4. Review for alignment with the Style and Safety rules below before considering the chapter complete.

## Logging Workflow
- After each meaningful writing or editing session, add a log file in `logs/` named `YYYY-MM-DD_chXX_sessionNN.md` (e.g., `2026-01-04_ch03_session02.md`).
- Summaries should include:
  - What changed.
  - Outstanding TODOs.
  - Any research needs or blockers.

## Style
- Keep prose simple, student-friendly, and grounded in accurate cognitive science concepts.
- Favor concrete explanations, short paragraphs, and purposeful examples; remove fluff.

## Safety
- Do not invent citations or sources. If a reference is uncertain, add `TODO` with what needs verification instead of guessing.
- Flag knowledge gaps explicitly so future revisions can resolve them.
## Full Access Safety Protocol (always)
- Scope: operate only inside this repo. Do not access other folders.
- No network actions unless I explicitly say: "ALLOW NETWORK".
- Never edit: /exports/*
- Do not modify /templates/* unless I explicitly request.
- For any change: (1) state plan + files to edit, (2) apply changes, (3) summarize what changed.
- Prefer small, reversible edits; do not mass-rewrite without asking.
- After each completed task, propose the exact git commands to commit.
