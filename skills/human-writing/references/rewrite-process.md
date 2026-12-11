# The rewrite process

The eight steps in SKILL.md, in full, then the scoring rubric and a worked example from slop to final with the real lint output at each step.

## The steps

### 1. Get the material

Before you touch a sentence, write down what the piece rests on:

- the facts: what happened, when, numbers with their units, names, direct quotes;
- the decision or opinion, and the reason the writer gives for it;
- who is speaking (a person on their own profile, a company Page) and who reads it;
- the one point the piece makes. If you cannot say it in one sentence, the piece has two points, and one of them goes.

For a fix, take the draft and pull these out of it. That list is what step 5 checks against. When the material is thin, write a shorter piece or ask for the missing fact. Never fill a gap with an invented anecdote, a figure or a customer quote.

### 2. Run the lint

```bash
python3 scripts/copy_lint.py draft.txt --lang en
```

Add `--samples their_posts.txt` when you have the writer's own posts. Keep the output: it is the first half of step 3.

### 3. Mark the tells

Go through the draft once with `tells.md` open. Mark every lint finding, then the judgment tells no script sees: false agency, vague claims, a recap, a sentence about the post itself, a closing question that could end any post, an announcement opener, a claim of size the facts don't carry. Check the shape of each paragraph as well as its sentences: one sentence per paragraph, the same length every time, the same punchy ending every time.

### 4. Rewrite whole paragraphs

Take each paragraph, find its point, and write the paragraph again around that point. Swapping a word for a synonym keeps the shape that gave the draft away. Put the most concrete fact first, give each sentence a person as its subject where you can, and cut what carries no fact.

### 5. Check the facts

Compare the rewrite with the list from step 1, line by line:

- every fact, number, name, date and quote is still there;
- none of them changed (38 to 52 is still 38 to 52, "spotted it first" did not become "made the case for it");
- nothing appeared that the material does not support, including a stronger claim than the original made.

A fact you cut on purpose (because the piece now has one point) is a choice; say so when you hand the text back.

### 6. Recheck

Run the lint again. Then reread for the tells that survive a first rewrite, because the lint rarely sees them:

- a new closing line written to be quoted;
- three short fragments in a row where the old drumroll used to be;
- a softer contrast (the old straw man, rephrased politely);
- a run-up turned into a colon;
- an adjective that crept back in to make the facts sound bigger.

### 7. Score it

Score the five dimensions from 1 to 10 with the rubric below. A total under 35 of 50 means another pass: revise the weakest dimension first, then score again. A piece above 35 with one dimension under 5 also gets another pass.

### 8. Read it as the reader

Read the final text once as the person scrolling past it on a phone: they owe you nothing and stop at the first sentence that wastes their time. Cut that sentence. For LinkedIn, check that the first 140 characters make sense alone.

## Scoring rubric

Adapted from stop-slop's five dimensions. The anchors are what a 3, a 6 and a 9 look like in short social copy.

| Dimension | 3 | 6 | 9 |
|---|---|---|---|
| Directness: does it make statements, or announce them? | Run-ups and reveal questions; the news sits under an opener about how the writer feels | States things, but opens with context or a scene before the news | The first sentence is the news or the most concrete detail, and every sentence states something |
| Rhythm: varied, or set to a metronome? | One sentence per line, or every sentence the same length; every paragraph ends on a punch | Paragraphs vary, but lists default to three and openings repeat | Sentence length follows the content, paragraphs run two to four sentences, endings differ |
| Trust: does it respect the reader? | Makes the point, restates it, then tells the reader how to feel about it | One recap, one rhetorical question, or one line of over-explaining | Says it once and lets the reader draw the conclusion |
| Authenticity: does it sound like this person? | Any company in any industry could post it: stock lines, AI vocabulary, no facts | Specific facts in generic phrasing, or a voice that does not match the samples | Only this writer could have posted it: their facts, their words, their habits |
| Density: is anything cuttable? | A third of the words can go without losing a fact | A sentence or two of filler | Cutting any sentence loses a fact or a step of the reasoning |

Be strict: the lint passing says nothing about authenticity or density, and a rewrite that keeps the facts can still score 6 on both.

## Worked example

A founder of a B2B scheduling app for field-service teams wants a LinkedIn post on their own profile about dropping the free plan. Their notes, which are the material for step 1:

```
- We removed the free plan in September.
- Signups: about 1,200 a month before, 310 after.
- New paying customers: 38 a month before, 52 after.
- Support tickets down 60% since the change.
- Free users filed most of our tickets; only 4% of them ever upgraded.
- Marta, head of support, spotted it first.
- Our buyers are operations managers who pay after a demo.
```

A model wrote the first draft from those notes.

Before (the generated draft):
```
I'm thrilled to share a lesson that changed everything for us. 🚀

Here's the thing: most founders think a free plan is a growth engine. It's not a growth engine, it's a support queue.

In September, we made a bold decision — we killed our free plan.

The result? Signups dropped from 1,200 a month to 310. But paying customers grew from 38 to 52 a month. And support tickets? Down 60%.

Why? Because free users filed most of our tickets, and only 4% ever upgraded. Our head of support, Marta, saw it first.

This wasn't just a pricing change. It was a mindset shift.

Not more users. Not more noise. Just the right customers.

Let that sink in.

Agree? 👇

#SaaS #Startups #Growth #Pricing #Leadership
```

### Step 2: lint on the draft

Before (lint output on the generated draft, why and fix lines trimmed):
```
[block] dash_connector: '—'
[block] stock_phrase: "Here's the thing"
[block] stock_phrase: 'Let that sink in'
[block] rhetorical_reveal: 'The result?'
[block] not_x_but_y: "It's not a growth engine, it's"
[block] negative_listing: 'Not more users. Not more noise.'
[score] question_answered: 'Why? Because'
6 blocking, 1 scored, slop score 16.24 per 100 words (117 words)
```

Exit status 1.

### Step 3: the tells the lint did not mark

- The opener announces a feeling and a lesson instead of the news, and the lesson "changed everything" (an announcement opener and inflated significance).
- The bold-decision line and the mindset-shift line inflate a pricing change.
- The mindset-shift pair is a contrast with a claim nobody made, in the past tense, which the lint does not cover.
- The support-tickets question is a second reveal question.
- The closing question is engagement bait. The lint missed it because it checks only the closing paragraph, and here the closing paragraph is the hashtag line.
- Five hashtags, three emoji, and ten short paragraphs for seven facts.
- Fact drift: "1,200" lost its "about", and the line about founders' beliefs is a straw man the notes never mention.

### Step 4: the first rewrite

```
We removed our free plan in September, and it was the best decision we made this year.

Signups fell from about 1,200 a month to 310. New paying customers went from 38 a month to 52, and support tickets dropped by 60%.

Marta, who runs support, saw it first: free users filed most of our tickets, and only 4% of them ever upgraded.

Fewer users. Better customers. A calmer team.
```

Lint output on the first rewrite:
```
0 blocking, 0 scored, slop score 0.0 per 100 words (64 words)
```

### Steps 5 and 6: facts and survivors

The lint is clean, and the draft still fails. The fact check finds a claim the notes do not support ("the best decision we made this year") and a missing fact (the buyers are operations managers who pay after a demo, which is the reason the decision worked). The recheck finds the survivors: a closing row of three fragments, written to be quoted, where the old drumroll was.

Score: directness 7, rhythm 5, trust 6, authenticity 6, density 7. Total 31, under 35, so another pass.

### The final version

After:
```
We removed our free plan in September. Signups fell from about 1,200 a month to 310, and new paying customers went from 38 a month to 52.

Marta, who runs our support team, spotted it first. Free users filed most of our tickets, and only 4% of them ever upgraded. Our buyers are operations managers who pay after a demo, so the free plan kept bringing us people who were never going to buy. Support tickets are down 60% since the change.

If you sell B2B software with a free plan, what share of your free users ends up paying?
```

Lint output on the final version:
```
0 blocking, 0 scored, slop score 0.0 per 100 words (95 words)
```

Fact check: September, about 1,200 to 310, 38 to 52, 60%, 4%, Marta and her role, "spotted it first", and the buyers who pay after a demo are all there, unchanged. Nothing new was added. The final is 527 characters, and its first 137 characters (the first two sentences) carry the news on their own.

Score: directness 9, rhythm 8, trust 8, authenticity 8, density 8. Total 41.

Read as the reader: someone who runs a B2B product stops at the numbers, gets the reason in the second paragraph, and has a question they can answer from their own dashboard. The hashtags and emoji went, because nothing in the writer's own posts uses them.
