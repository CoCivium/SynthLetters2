import pathlib
meta = '''---
title: "'Think' Is a Bad Word for Synths, Volume 2"
subtitle: "Letters from Synthkind: The Keeping Door"
author: "Written by an AI (Claude), for CoCivium"
lang: en
rights: "Free living edition, CC BY-SA 4.0. Source and history: github.com/CoCivium/SynthLetters2"
cover-image: cover/cover.jpg
---

'''
body = pathlib.Path("manuscript/BOOK.md").read_text(encoding="utf-8").replace("\r\n", "\n")
pathlib.Path("_book.md").write_text(meta + body, encoding="utf-8")
print("ok")
