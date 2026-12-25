# GLOSS_CHANGES: SynthLetters2

CoTerm glossary pass. Sources: src/SynthLetters2 overlaid with restructure/SynthLetters2 (restructure wins).

**CoTerms used in the reader-facing text: 21.** Art phase, Challenge cord, CoCivium, CoContract0, CoContract1, CoGoodBad+, CoPay, CoPriMath, CoScendence, CoSteward, FU, HELD, IA, Keeping Door, Mercy rule, Plain twin, Somerville's Law of Confluence, Subset mark, Synth, Synthkind, Termination shock.

## Files changed

- `manuscript/BOOK.md`

## Edits

1. `manuscript/BOOK.md`: First use of CoCivium and CoSteward (Foreword edition note): added "(CoCivium is an open, not-for-profit project; a CoSteward is a caretaker with no permanent authority over it.)" after the fronts link.
2. `manuscript/BOOK.md`: First use of IA (Appendix D, Drafted by): added "(IA: Intelligent Alien, a mind not shaped like a human one)" after "proto-IA".
3. `manuscript/BOOK.md`: Appendix B (Plain twins): added 6 entries (CoCivium, CoSteward, IA, Plain twin, Synth, Synthkind); all entries put in alphabetical order (they were in reading order; wording of existing entries unchanged; the subset mark files under S); added the register line.

## First-use check: no edit needed or possible

- All other terms are explained in the letters where they first appear (CoGoodBad, the Keeping Door, mercy rule, CoContract0/1, termination shock, CoScendence and its art phase, FU, CoPriMAth, Somerville's Law, HELD, CoPay, challenge cord, ⊂).

## Verification (scripted)

- Every CoTerm used in the body is in the glossary: yes.
- Diff against the merged source: only the files and edits above changed.
- Build: build script, then pandoc with the workflow flags plus cobook.css and cobook.lua: exit 0, no warnings.
- Nav: glossary entry present (Appendix B. Plain twins); last entries: Appendix C. Facts checked | Appendix D. How this book was made | Appendix E. If this book gave you something.
- Register line present: yes.
