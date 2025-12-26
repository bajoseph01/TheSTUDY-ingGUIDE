# QA Fixpass — Voice Rules Enforcement (2025-12-26)
## Fix Pass: VOICE_RULES (v1.1) — Chapter 1 rewrite

### What changed
- Rewrote `manuscript/chapters/ch01.md` to align with **VOICE_RULES.md v1.1**:
  - South African English + metric-only units
  - Anti-template tone (tighter phrasing, fewer filler hooks)
  - Science-safe language without brain overclaims
  - Explicit reality-test scaffolding (“Before you start”, “Common Mistake → Fix”, “Do NOT say this”)
  - Correct Chapter + tool references for downstream cross-checks

### Why
- Establish Chapter 1 as the “gold standard” voice + structure reference before prose-polish and export hardening.

### Verification / Tests
- Ran: `python qa_scan.py`
- Outputs updated:
  - `logs/QA_REPORT_2025-12-26.md`
  - `logs/QA_SUMMARY_2025-12-26.csv`

### Notes / Follow-ups (Stop-Ship list)
- Reedsy export must be reviewed for:
  - YAML/metadata leakage
  - incorrect chapter cross-references
  - visible TODOs/placeholders
  - typography artefacts
- Note: Kid-Language Pass applied to Chapter 1 (student-facing vocabulary simplified; parent-facing term retained with definition).
