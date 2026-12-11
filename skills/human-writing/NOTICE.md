# Notice

This skill adapts two MIT-licensed projects. POPJAM rewrote and reorganized the material for short social copy (LinkedIn text posts first), added the LinkedIn playbook, the English and Turkish notes, the examples, the evals and the lint script (`scripts/copy_lint.py` with `scripts/patterns.json`), and changed the wording throughout. No upstream file is included as is.

## humanizer

**humanizer** by Siqi Chen (blader), https://github.com/blader/humanizer, version 4.0.0 (`SKILL.md` frontmatter), read at commit a32f244 on 2026-12-11.

Adapted from it:

- The catalog of AI-writing tells and its grouping by strength: staging instead of stating (contrasts with a claim nobody made, one-line closers and dramatic fragments, sayings that sound deep, staged run-ups, arguing with no one), rhythm by rule (forced triads, repeated openings, dashes as the default connector, stacked qualifiers, passive voice), inflation and borrowed authority (overused AI words, inflated significance, shallow "-ing" phrases, sales language, borrowed authority, avoiding "is"), formatting by rule (decorative bold, decorative headings), chatbot residue, writing about the document, and re-explaining what the reader knows. humanizer draws these from Wikipedia's "Signs of AI writing" (WikiProject AI Cleanup).
- The rewrite process: mark the tells, rewrite, check that no fact, name, number, date or quote was lost, recheck the tells most likely to survive, then write the final version.
- The rule that a writer's own sample overrides the catalog, dashes included, and that informal human text is left alone unless it shows two unrelated tells or chatbot residue.

```
MIT License

Copyright (c) 2025 Siqi Chen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## stop-slop

**stop-slop** by Hardik Pandya (https://hvpandya.com), https://github.com/hardikpandya/stop-slop, read at commit 8da1f03 on 2026-12-11. The project has no version number; its changelog's latest entry is dated 2026-01-13.

Adapted from it:

- The core rules: cut filler; break formulaic structures (binary contrasts, negative listing, dramatic fragmentation, rhetorical setups, a question answered at once, false agency); active voice with a human subject; specific over vague; "you" over "people"; varied rhythm with two items over three; no em dashes; trust the reader; cut lines that sound like pull quotes.
- Its phrase lists (throat-clearing openers, emphasis crutches, business jargon, filler adverbs, filler phrases), which fed the English stock-phrase and adverb lists.
- The scoring rubric: directness, rhythm, trust, authenticity and density, each from 1 to 10, with revision below 35 of 50. The anchors for a 3, a 6 and a 9 in `references/rewrite-process.md` are POPJAM's.

```
MIT License

Copyright (c) 2025 Hardik Pandya

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Other sources

The LinkedIn figures in `references/linkedin.md` come from AuthoredUp's post analyses and from Richard van der Blom's LinkedIn algorithm report, cited there by name. No text from either is reproduced.
