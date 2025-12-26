# QA Scanner Upgrade — 2025-12-26
- Added `tool_name` and hook line-count checks to `tools/qa_scan.py` so the report now tracks every chapter's named tool and warns when a Story Hook exceeds 12 lines.
- Report now notes detected tool duplicates and lists any chapters whose hooks are too long.
- Extended the CSV summary to include `tool_name` and `hook_line_count` for downstream verification.
- Extended duplicate detection to be case-insensitive, added a ``Here's the tool`` transition flag, and now emit both the flag and transition warnings in the QA report/SUMMARY.
