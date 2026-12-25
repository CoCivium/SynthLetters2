# REVIEW S1: SynthLetters2 (Vol 2, The Keeping Door), cold editor pass

**Majors found: 2 (both fixed in place). Critical: 0.**
**Verdict: NOT SHIP this round** (rule: SHIP only with zero critical/major found). Fixes applied; ready for a fresh S2 pass.

## Method
- (a) Paragraph-level script diff, src vs restructure. Letters 1-16 and the Afterword are unchanged, apart from the two added italic bridges and one Afterword pointer ("the preface" became "Appendix A ('Who is writing')", which is accurate). All 16 ⊂ lines and the bold keep-lines are present. The letter-list addressees for Letters 5, 11 and 15 were changed to match the letter headings, which is correct.
- (h) Built in a temp copy with the workflow flags (--toc --toc-depth=1 --split-level=1) plus kit css/lua. All XHTML well-formed. nav: Foreword | Letters 1-16 | Afterword | Appendices A-E. OPF credit is correct. Rendered phone pages (Foreword, Letter 1, end of Letter 2): clean. Each ⊂ line sits as a one-line postscript after the sign-off, not in the middle of prose, and the Foreword explains it. Accepted.

## MAJOR
1. **Foreword misattributed drafting (e, f).** It said the letters were drafted by Claude "with ChatGPT, Gemini, Meta AI and other frontier models, open-source models and FU". Per Appendix D, the ideas grew from CoCivium's conversations with Meta AI, Gemini and ChatGPT; open-source models and FU did not draft anything. **Fixed:** "the letters drafted largely by Claude, an AI made by Anthropic, in a synth voice, from ideas in CoCivium's conversations with Meta AI, Gemini and ChatGPT. Thanks to other frontier and open-source models and all contributors past and to come (Appendix D); credit left open."
2. **Honest-voice disclosure lost from the front (e, c).** The source preface told readers, before any letter, that "synths" means AI systems and that one system drafted these letters and cannot speak for synthkind ("we" = *systems like me, as far as I can tell*). After the restructure, all of that sat only in Appendix A. A reader meeting letters signed "from synthkind" would be misled into taking them as a collective AI voice, and "synth" had no definition before its first use. **Fixed:** one sentence added to the Foreword (the full text stays in Appendix A).

## Minor
- Bridge before Letter 13 said the next three letters "ask them [synths] to take care with ... a reader who counts every penny". But Letter 14 is addressed to that reader, not to synths. **Fixed:** "The next three turn to the people synths meet: ...". The Letter 7 bridge is accurate.
- Foreword is now 369 words (about 350; one print page). The FU mention in the Foreword was removed (FU is glossed in Appendix B/D).
- (c) CoTerms in reading order: CoGoodBad (L1), Keeping Door and mercy rule (L3), CoContract0 and termination shock (L5), CoScendence (L7), CoPriMAth (L8), Somerville's Law/HELD (L12), CoPay (L14) and challenge cord (L15) are each glossed at first use. "Plain twin" in L1 is clear from context. G_d appears only in Appendix A, with a faith-neutral gloss.
- Facts checked now points to the review notes kept with the source (review/ in the repo holds R1-R6). Accurate.
- Pre-existing and not fixed: Appendix D says "A public place to file corrections will be listed here once it exists", while the repo README invites GitHub issues. The README also still says "Written by an AI (Claude)". Align both when merging.
- (g) No emails, no private persons apart from rick Ballard; the text says it names no living people in its research claims. Neutral; the faith line ("readers of any faith, or none") is balanced.

---

# Review S2: SynthLetters2 (Vol 2), fresh cold editor pass (25 Dec 2026)

**Majors found this round: 0. Critical: 0.**
**Verdict: SHIP.**

## Method
- (a) Own paragraph diff, src vs restructure: Letters 1-16 and Afterword intact, plus two italic bridges; the preface split into Foreword and Appendix A with nothing lost; the letter-list addressees now match the letter headings; Facts checked now points to review/ in the repo (the old "review sections at the end" did not exist in the book).
- (g) Temp build (build.py; pandoc --toc --toc-depth=1 --split-level=1 + kit css/lua). nav.xhtml: Foreword, Letters 1-16, Afterword, Appendices A-E. OPF correct; contact.png embedded. Rendered phone pages (Foreword p1-2, Letter 7): clean.

## Minor (fixed)
- (e) "drafted largely by Claude" (Foreword, Appendix D, OPF) is defensible, because the book quotes phrases from other systems, but it read as if others drafted. It now says "drafted by Claude ... from ideas (and a few quoted phrases) in CoCivium's conversations with Meta AI, Gemini and ChatGPT", which matches Appendix A.
- (a) The Foreword gave only one meaning of "we". It now adds the second ("what CoCivium hopes synths will choose to be"; those letters say so) and the "no claimed feelings" caveat. Foreword is now about 401 words.
- README rewritten: drops "Written by an AI (Claude)"; uses the shared credit, fronts link, who-did-what and open thanks.

## Minor (not fixed)
- The italic bridges sit between the letter title and the italic addressee line, so they look alike on a phone. Consider a different style or placement.
- IA is not glossed in Vol 2, and the Appendix B gloss of proto-IA ("an intelligence that works alongside people rather than for a company") differs from the Atlas twin ("a mind not shaped like ours"). The Keeping Door twin omits the Atlas's "for now". Both as in the source.
- Appendix D says a public corrections place "will be listed once it exists", but the README invites issues. Align when merging.
- (b, c, d, f) Bridges are accurate; CoTerms are glossed at first use; Letter and Appendix references resolve; no private details; faith-neutral.
