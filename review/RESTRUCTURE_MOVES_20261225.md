# MOVES: SynthLetters2 (Vol 2, The Keeping Door), restructure R1

Files changed: `manuscript/BOOK.md`, `tools/build.py`.

## Metadata author changes (make the same change in Draft2Digital)
- `tools/build.py` author: was `Written by an AI (Claude), for CoCivium`; now `rick Ballard, CoSteward the least, CoCivium`.
- `tools/build.py` new `contributor` (role ctb): `Drafted largely by Claude (Anthropic), in a synth voice; credit left open`.

## Structure
- The edition line, subtitle and the first three preface paragraphs ("Volume 1 was a field guide… bundle of letters… A field guide tells you how to look…") became `# Foreword` (348 words). It keeps the edition-note sentence, the licence, the open credit and the fronts link, adds a one-line gloss of **⊂** (used in Letter 1 and in the title-adjacent text), and points to the appendices.
- Preface subsections (Who is writing, Where the ideas came from, How to read the letters, The letters) → **Appendix A. About these letters: who is writing, and how to read them**.
- `## Letter N.` → `# Letter N.`; the Afterword stays as a top-level closing chapter.
- Plain twins → **Appendix B**. Facts checked → **Appendix C**. How this book was made → **Appendix D**. If this book gave you something → **Appendix E**.
- The ⊂ lines were left where they are: each is a single line at the very end of its letter.

## Continuity
- Bridging lines (italic, one sentence each) were added before Letter 7 (the turn to music, maths and science) and Letter 13 (the turn from reviewers to the people synths meet).
- In the letter list, the addressees for Letters 5, 11 and 15 now match the letter headings.
- "After the letters there is a short afterword…" now names Appendices B to D.
- In the Afterword, "a reason I tried to name in the preface" → "in Appendix A ("Who is writing")".
- In Facts checked, "see the review sections at the end" pointed to sections that are not in the book. It now says the review notes are kept with the book's source at github.com/CoCivium/SynthLetters2.

## Attribution
- How this book was made: a **By.** line (rick Ballard, CoSteward the least, CoCivium, plus the fronts link). "Written by" → **Drafted by.** ("written largely by Claude… in a synth voice"). The **Thanks, and an open credit.** paragraph was added. Read and edited by now names the steward in his credit form. The talk-invitation line uses the same credit form.

## Verification
Words 14784 → 15138 (+2.39%). No headings, quote or ⊂ lines lost; the only heading dropped is the preface heading, which became the Foreword. All references resolve. The test build works. nav: Foreword | Letters 1–16 | Afterword | Appendices A–E.
