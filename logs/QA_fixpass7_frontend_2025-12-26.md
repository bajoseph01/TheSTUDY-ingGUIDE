# QA Fixpass 7 – Front-End Polish (2025-12-26)

## Chapter updates
- Ch01 – CHAPTER 1: Memory Hammer Foundations: replaced the top metadata bullets with YAML front matter, ensured the first visible line is the real H1, and renamed the 2.1/2.3/2.4/3.0 headings to Hook / Why this works / How to do it / Parent Corner.
- Ch02 – CHAPTER 2: Spaced Repetition—The Forgetting Curve's Best Friend: inserted YAML front matter for tool/purpose/status/3P Tag, kept the H1 as the chapter title, and switched the internal headings to the new reader-facing labels.
- Ch03 – CHAPTER 3: Active Recall—Hammer the Nail Yourself: added metadata front matter, dropped the old bullet block, and renamed the Hook, Why this works, How to do it, and Parent Corner headings.
- Ch04 – CHAPTER 4: Interleaving—Mix It Up to Learn Faster: migrated the metadata to YAML and updated the main 2.x/3.x headings as required.
- Ch05 – CHAPTER 5: Metacognition Dashboards—Plan, Test, Adjust: replaced the old metadata list with YAML, ensured the H1 stays, and renamed the Hook / Why this works / How to do it / Parent Corner labels.
- Ch06 – CHAPTER 6: Focus Environments—Build the Study Launchpad: added structured front matter and reader-facing headings.
- Ch07 – CHAPTER 7: Motivation Systems—Tiny Wins, Real Momentum: swapped metadata bullets for YAML and aligned the 2.1/2.3/2.4/3.0 headings with the new names.
- Ch08 – CHAPTER 8: Collaboration Scripts—Teachers, Parents, Study Buddies: inserted YAML metadata and refreshed the Hook/Why this works/How to do it/Parent Corner headings.
- Ch09 – CHAPTER 9: Test-Day Translation—From Practice to Performance: metadata now lives in YAML front matter and the main headings use the requested reader-facing language.
- Ch10 – CHAPTER 10: Maintenance Mode—Keep the System Rolling: added the YAML block, kept the title H1, and renamed the Student Pages and Parent Corner headings accordingly.

## Scanner updates
- Updated `tools/qa_scan.py` so it parses YAML front matter for `tool` and `p3_tag`, keeps the old fallbacks, and expects the new Hook / Why this works / How to do it / Parent Corner heading names when checking chapter structure.
- Confirmed the scanner still runs through all chapters with the new structure (see QA report + summary in this run).
