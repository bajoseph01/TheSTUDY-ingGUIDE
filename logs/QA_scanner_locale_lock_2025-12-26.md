# QA Scanner Locale Lock — 2025-12-26
- `tools/locale_lock.yml` defines South African English + metric defaults for hard bans (units/currency) and soft flags (spelling/local terms).
- Locale hits now appear in every QA report/summary via `python qa_scan.py` (see `logs/QA_REPORT_2025-12-26.md`).
- Command: `python qa_scan.py` -> `logs/QA_SUMMARY_2025-12-26.csv` includes `hard_locale_hits` and `soft_locale_hits` columns.
