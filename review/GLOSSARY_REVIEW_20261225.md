# REVIEW_G1: SynthLetters2 glossary pass

Reviewer: independent cold review, 25 December 2026.

**Majors: 0.**

## Findings
- Coverage: complete. All 14 earlier entries kept word for word (now in alphabetical order); 6 added (CoCivium, CoSteward, IA, Plain twin, Synth, Synthkind).
- Definitions match the letters and the atlas; IA = Intelligent Alien. "Signed from synthkind" is true (every letter ends *from synthkind*).
- First-use notes: CoCivium/CoSteward clause in the edition line (first use). The IA clause in Appendix D is accurate but comes after the glossary, where IA is first used (FU entry). It is redundant but harmless. Not changed.
- Note for steward (pre-existing body text, not changed): Letter 12 says CoCivium "is drafting a set of laws for the age of AI". That conflicts with the settled CoLaws wording.
- Privacy: clean. Diff: edition-line clause, glossary reordered and extended, Appendix D clause.
- Build: OK. Nav: Appendix B "Plain twins" between A and C; render OK.

## Method
- Pre-glossary state rebuilt as src/<Repo> overlaid with restructure/<Repo> (CognocartaConsenti: the three files the restructure renamed were dropped). Full diff against the merged copy; gloss and gloss_out compared byte for byte.
- Coverage by script: every atlas term and variant (coterm_atlas_r0.json, terms + long_tail), every Co[A-Z] coinage and every "+" coinage in the reader-facing text (glossary excluded, URLs excluded), checked against the glossary entries; companion terms also checked case-insensitively and read in context.
- Definitions read against the book's own uses and the atlas; steward-settled meanings checked (IA = Intelligent Alien; OE; CoLaws never "laws").
- Privacy: added text scanned for emails and two-word proper names.
- Build: tools/build.py, then pandoc with the workflow flags plus kit cobook.css and cobook.lua; nav read and every nav link resolved; glossary page rendered with kit/render.py.

## After reading GLOSS_CHANGES.md
- Edit 2 says the IA note marks the "first use of IA" (Appendix D). The first use is actually in Appendix B (the FU entry, "proto-IA"). The note is harmless, and the glossary's IA entry sits two lines below that first use. MINOR, log wording only.
