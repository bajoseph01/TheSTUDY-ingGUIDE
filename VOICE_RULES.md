# VOICE_RULES — The STUDY(ing) Guide (v1)

**Version:** 1.1 (2025-12-26)  
**Binding rule:** This file remains the single source of truth. When updated, the newest version rules override older wording where they conflict.

## 1) Audience & Tone
- Primary: South African parents + learners ages 10–14.
- Voice: warm, confident, practical. Sounds like a real teacher, not a template.
- No “AI-ish” phrasing: avoid repetitive patterns, moralising, or over-polished slogans.

## 2) Locale Lock (South Africa)
- Metric units only (cm, m, km, g, kg, ml, litres).
- South African/British spelling: colour, favourite, centre, organise, travelling, maths.
- Prefer local-neutral terms: “lift” (not elevator), “pavement” (not sidewalk).
- Avoid US culture cues and sports references unless universal.

## 3) Front-End vs Back-End Labels
- Reader must NEVER see internal scaffolding labels:
  - “Applied Template…”, “cold open”, “WOT tag”, “p3_tag”, YAML blocks, debug dividers.
- Metadata (tool, 3P tag, status) may exist ONLY as hidden YAML, and must be stripped from exports if it leaks.

## 4) Structure Must Stay, Headings Must Read Human
Keep the chapter engine sections, but headings must be reader-friendly:
- “Hook” (not cold open)
- “Why this works”
- “How to do it”
- “Parent Corner”
- “Workbook”
- “Chapter Close”

## 5) Style Rules (Anti-Robotic)
- Hooks vary by ch


---

## v1.1 Additions — SA Locale-Lock + Anti-Robotic + Export Safety (Stop-Ship)

### Locale-Lock (Non-negotiables)
- South African English spelling: colour, organise, practise (verb), programme.
- Use: Grade, Term, marks, test, exam, timetable.
- Metric only: m / km, g / kg, mL / L. No gallons/inches/pounds/Fahrenheit.
- If money appears: use R (rand) and keep examples realistic.

### Science-safe language
- Prefer: “Research suggests…”, “tends to…”, “a good rule of thumb…”, “most learners find…”
- Avoid: brain “miracle” claims (rewires instantly, left/right brain myths, “10% of your brain”).
- Health boundary: habits yes; diagnosis/treatment promises no.

### Anti-robotic writing (stop template vibes)
Banned filler phrases:
- “Let’s dive in…”, “In today’s fast-paced world…”, “It’s important to note…”
- “Unlock your potential…”, “Without further ado…”, “In conclusion…”
Freshness rules:
- Vary sentence openings (don’t start 5 lines with “You…”).
- Use contractions for warmth (you’re, don’t).
- Short paragraphs (2–5 lines on a phone).
- Strong verbs > extra adjectives.
- If it reads like generic self-help, rewrite.

### Reality-test elements (keep, but write naturally)
- “Before you start”: 2–4 bullets, practical setup.
- “Common Mistake → Fix”: mistake kids actually make + one action fix.
- “Do NOT say this”: short, sharp, slightly humorous; include the better replacement line.

### Cross-references must be accurate
- Format: “See Chapter X: Tool Name.”
- Never guess. If unsure, remove until verified.

### Stop-ship placeholders
- No TODO / TK / [INSERT] / “coming soon” inside manuscript.
- Draft notes belong in logs/.

### Export safety (Reedsy/Pandoc)
- No YAML front matter inside chapter files (no --- blocks).
- Keep machine-readable metadata out of manuscript text; put it in logs/ or tooling instead.
