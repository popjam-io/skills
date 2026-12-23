---
name: human-writing
description: Write or fix short copy so it does not read as AI-written. LinkedIn text posts come first, then paid ads (headline, body, button and the words printed on the visual), X posts, Instagram captions, short emails and other social copy, in English and Turkish. Bundles a deterministic lint (scripts/copy_lint.py) for the tells readers spot, such as em dashes between clauses, contrasts with a claim nobody made, stock lines, reveal questions, engagement-bait closers, one sentence per line and markdown in a feed, plus a rewrite process that keeps every fact, name, number and quote. The writer's own past posts override the rules. Use it whenever the user wants to write, rewrite, edit, humanize, de-AI or check a post, ad, caption or email, says a draft sounds like ChatGPT, AI, generic, salesy or "too LinkedIn", wants a LinkedIn post from notes or facts, or wants copy in their own voice, even if they never mention AI.
license: MIT
metadata:
  author: POPJAM (https://popjam.io)
  adapted-from: https://github.com/blader/humanizer (v4.0.0, MIT, (c) 2025 Siqi Chen) and https://github.com/hardikpandya/stop-slop (MIT, (c) 2025 Hardik Pandya)
  tags: copywriting, linkedin, social-media, editing, ai-writing, turkish, popjam
---

# Human writing

> Adapted from [humanizer](https://github.com/blader/humanizer) by Siqi Chen (blader) and
> [stop-slop](https://github.com/hardikpandya/stop-slop) by Hardik Pandya, both MIT (see `NOTICE.md`).
> The LinkedIn playbook, the Turkish notes and the lint script are POPJAM's own.

Readers have learned what generated copy sounds like, and they scroll past it. This skill writes and fixes short copy so it sounds like the person or brand who posts it: a founder on their own LinkedIn profile, a company Page, an X account, an Instagram caption, a short email. You can use it directly to write or fix your own posts. POPJAM's post-writing agent reads a distilled version of it as part of its prompt, so this file and its references are the fuller source.

There are three parts: the rules below, a rewrite process that never loses a fact, and `scripts/copy_lint.py`, a standard-library lint for the tells a machine can find. Passing the lint is the minimum. A post can pass it and still read as generated, so the judgment tells in `references/tells.md` still need a careful read.

## When to use it

- Writing a post, caption or short email from notes, facts or a brief.
- Fixing a draft that sounds generated, salesy or templated, whether a person or a model wrote it.
- Checking copy before it goes out.
- Making a draft sound like one writer, given a few of their real posts.

LinkedIn text posts come first. For any LinkedIn post, read `references/linkedin.md` before writing, whether a person posts it on their own profile or a company posts it on its Page.

Paid ads work differently from posts: they lead with the product and the offer, and stop. For any ad, or any words that go on an image or video, read `references/ads.md` before writing, and `references/turkish-ads.md` when it is in Turkish.

Leave informal human writing alone: lowercase, slang, fragments, abbreviations and anger at full strength are a person's voice. Rewrite it only when it shows two unrelated tells, or any chatbot residue. A watched phrase inside a quote, a name or a title stays, and so do code and data. Text with no tells comes back unchanged, and you say so.

## The rules

Each rule has a short example. Before blocks show what not to write; never reuse their wording.

**1. Lead with the point or the most concrete detail you have.** The first line must make sense on its own, because feeds cut the rest (LinkedIn cuts at about 140 characters on mobile).

Before:
```
In today's fast-paced world, finance teams face more pressure than ever.
```
After, using the numbers from the brief:
```
Our customers close their books in 4 days now. Last year it took them 9.
```

**2. One point per piece, built from first-hand material.** What happened, a number you have, a decision and the reason for it. Never invent an anecdote, a number, a quote or a customer to make it vivid. If the material is thin, write a shorter piece or ask for the missing fact.

Before, when no customer said this:
```
One customer told me: "This tool changed everything for our team."
```
After, using what the brief did say:
```
Three customers asked for the same export in one week, so we built it.
```

**3. Say what it is.** Drop the contrast with a claim nobody made, and the list of what something is not. A contrast stays only when it corrects a belief your reader holds and you can say whose belief it is.

Before:
```
It's not a tool, it's a teammate. Not a feature. Not a dashboard. A new way of working.
```
After:
```
It reads every invoice and flags the ones that don't match a purchase order.
```

**4. Trust the reader.** No run-up that announces a point, no question you answer in the next breath, no recap, no one-line dramatic closer.

Before:
```
Here's the thing: we raised prices. The result? Revenue doubled in two months. Let that sink in.
```
After:
```
We raised prices, and revenue doubled in two months.
```

**5. Plain words, with a person doing the verb.** Write "is", "use", "help" and "important". Name the actual thing instead of praising it, and make a person or the reader the subject ("you" beats "people").

Before:
```
Our robust platform serves as a game-changer, empowering finance teams to leverage invoice data.
```
After, naming what the app does:
```
Finance teams use our app to see which invoices are late and who owes them.
```

**6. Vary the rhythm.** Paragraphs of two to four sentences, never one sentence per line. Mix short sentences with long ones. Two items usually beat three, and not every list needs three.

Before:
```
We shipped.
We learned.
We grew.
```
After, with the facts behind it:
```
We shipped the export in March. Half our customers used it in the first week, which told us more than the survey had.
```

**7. Punctuate like a person typing in a feed.** Periods, commas, colons and parentheses. No em or en dash between clauses, and no hyphen standing in for one. No markdown bold or headings (feeds print the asterisks), no emoji bullets, no Title Case headings.

Before:
```
We rebuilt onboarding — and it paid off: setup takes one day, not five.
```
After:
```
We rebuilt onboarding. Setup now takes one day instead of five.
```

**8. End on the point.** Most posts end when the point is made. A closing question is fine when it belongs to this post and you want the answers. A generic question, a question for the reader added to a post about what you did, or a request to like, share or comment, is not.

Before:
```
What do you think? Agree? Drop your thoughts below!
```
After:
```
If your team still closes the month in spreadsheets, how many days does it take?
```

**9. The writer's own samples win.** A habit their real posts show (dashes, emoji, hashtags, lists, one-line paragraphs) is their voice. Use it at about the rate they do. See "Their voice beats these rules" below.

## The process

1. **Get the material.** For a new piece, write down the facts you have (what happened, numbers, names, quotes, the decision) and the one point the piece makes, before drafting. For a fix, take the text as it is and list its facts.
2. **Lint it:** `python3 scripts/copy_lint.py draft.txt --lang en` (or `--lang tr`).
3. **Mark the tells:** the lint's findings, plus the judgment tells in `references/tells.md` that no script sees (false agency, vague claims, a recap, a sentence about the post itself).
4. **Rewrite whole paragraphs** around their point. Swapping words one at a time keeps the shape that gave the draft away.
5. **Check the facts** against your list: every fact, number, name, date and quote is still there and unchanged, and nothing appeared that the material does not support.
6. **Recheck.** Run the lint again, and reread for the tells that survive rewrites: a new closing one-liner, a triad, a softer contrast, a run-up turned into a colon.
7. **Score** five dimensions (directness, rhythm, trust, authenticity, density) from 1 to 10 each. Under 35 of 50, revise the weakest one and score again.
8. **Read it once as the reader:** someone scrolling on a phone who owes you nothing. Cut what they would skip.

The rubric (what a 3, a 6 and a 9 look like on each dimension) and a worked example from slop to final, with the lint output at each step, are in `references/rewrite-process.md`.

**What to hand back.** For a rewrite, give the final text first, ready to paste. Under it: the lint summary line, the score, and a short list of what changed and why. Show the first draft and the tells that survived it only when the user asks. For a review, list each tell with the words that show it and a fix. When the copy lives in a file, change its prose only.

## Their voice beats these rules

When the writer gives you their own posts, or a brand gives you its past copy, their habits outrank this catalog. Put the samples in one file, separated by a line that holds only `---`, and run:

```bash
python3 scripts/copy_lint.py draft.txt --lang en --samples my_posts.txt --json
```

Every rule the samples trigger is skipped for the draft and listed under `allowed_by_samples`. Then:

- Match the samples on sentence length, punctuation, openings, emoji, hashtags and paragraph shape. If they use a dash in one sentence of ten, use one about as often, and nowhere near every line.
- The lint skips a whole rule when the samples trigger any part of it. One stock line in one sample turns `stock_phrase` off for all of them, so read the draft for the other stock lines yourself (`references/tells.md`).
- Samples never license invented facts, chatbot residue or engagement bait the writer does not use.
- One or two samples, or samples that look generated themselves, are weak evidence. Say so and lean on the rules.

With no samples, write the way a thoughtful person in that seat talks: a founder sounds like a founder explaining a decision to a peer, and a company Page sounds like the people who work there.

## The lint

Run from the skill folder (`skills/human-writing/`):

```bash
python3 scripts/copy_lint.py post.txt --lang en                         # English
python3 scripts/copy_lint.py post.txt --lang tr                         # Turkish
python3 scripts/copy_lint.py - --lang en < post.txt                     # from stdin
python3 scripts/copy_lint.py post.txt --lang en --samples my_posts.txt  # the writer's habits allowed
python3 scripts/copy_lint.py post.txt --lang en --json                  # machine-readable
python3 scripts/copy_lint.py post.md --lang en --markdown               # a channel that renders markdown (Reddit)
python3 scripts/copy_lint.py ad.txt --lang tr --ad                      # ad body, or the words on a visual
python3 scripts/copy_lint.py headline.txt --lang tr --headline          # one ad headline
```

- Exit status 1 means at least one blocking tell, 0 means none. Rewrite until it exits 0, then do the judgment read.
- `block` rules are high-precision tells, each worth a rewrite. `score` rules are fuzzy: one is fine, a cluster is not. The slop score is weighted tells per 100 words (a blocking tell weighs 3, a scored one 1); lower is better.
- `--lang` takes `en` or `tr`. Without it, only the structural checks run (dashes, markdown, one sentence per line, repeated openings, emoji bullets, Title Case headings). For Turkish always pass `--lang tr`, which folds a capital I to ı and İ to i the Turkish way so capitalized Turkish phrases still match. Run mixed-language copy once per language.
- `--ad` adds the rules for paid ads and drops the ones about line breaks and emoji, because real ads are laid out that way. `--headline` also checks the shape of one headline (two clipped sentences, a question, a final full stop).
- `--json` prints `blocking`, `scored`, `words`, `slop_score`, `allowed_by_samples` and `findings` (each with `rule`, `level`, `match`, `why`, `fix`).
- The rules live in `scripts/patterns.json`. POPJAM's backend vendors both files byte for byte, so change them here first.

The lint knows phrases and shapes. It cannot tell whether a fact is true, whether the point is worth making, or whether the post sounds like this writer. That part is yours.

## References

| Read this | When |
|---|---|
| `references/tells.md` | Step 3, or when someone asks why a line reads as AI. The catalog, strongest tells first, each with the fix and the lint rule that catches it. |
| `references/rewrite-process.md` | The first time you run the process, for a high-stakes piece, and whenever you score. Rubric and worked example. |
| `references/linkedin.md` | Any LinkedIn post, as a person or as a company Page: the first 140 characters, length, hashtags, links, closers, three full examples. |
| `references/ads.md` | Any paid ad, and any words that go on an image or in a video: how real ads are built, the tells of generated ones, how to fix a draft without losing a fact. |
| `references/turkish-ads.md` | Any ad in Turkish. Written in Turkish: fixed offer phrases, words that smell of translation, before/after pairs, spelling and ad rules. |
| `references/english.md` | Copy in English: plain-word swaps, contractions, jargon, notes for writers whose first language is not English. |
| `references/turkish.md` | Copy in Turkish. Written in Turkish, for a native reader: the habits of Turkish AI copy and what natural Turkish posts sound like. |
| `references/examples.md` | Before writing a format you have not done yet: X posts, Instagram captions, short emails, a Turkish LinkedIn post. |

`evals/evals.json` holds the cases this skill is tested against.
