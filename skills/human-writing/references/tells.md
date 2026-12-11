# The tells

The habits that make copy read as generated, strongest first. A strong tell is worth a rewrite on its own. A medium tell matters when there are two or more. A weak tell counts only in a cluster. The writer's own samples can turn any of them into voice (see SKILL.md, "Their voice beats these rules").

Every example of a tell sits in a Before block. Never reuse that wording. "Lint" names the rule in `scripts/patterns.json` that catches it; "judgment" means no script does, and you have to read for it.

Contents: strong tells 1 to 13, medium tells 14 to 25, weak tells 26 to 31, then what is not a tell in social copy.

## Strong tells

### 1. A contrast with a claim nobody made

Before:
```
It's not a tool, it's a teammate.
This isn't about software. It's about trust.
We're not selling dashboards. We're selling sleep.
Success isn't just about speed; it's about direction.
```

Readers notice it because it is the most common sentence shape in generated copy. It invents a wrong view, knocks it down and presents the knockdown as insight. The reader never held the wrong view.

Fix: write the second half as a plain claim with its evidence. A contrast stays only when it corrects a belief the reader holds, and you can say whose (for example, a figure most of your customers assume).

Lint: `not_x_but_y` catches the first, second and fourth lines, and the "because" version. The third line slips through, as do the uncontracted and past-tense forms, so read for them.

### 2. Listing what it is not

Before:
```
Not a feature. Not a dashboard. A new way of working.
It wasn't luck. It wasn't timing. It was the team.
```

Readers notice the drumroll: two negations build suspense for a point that would fit in one plain sentence.

Fix: state the last item as a sentence and give it one detail.

Lint: `negative_listing` catches the present-tense form in the first line. The past-tense form needs a read.

### 3. One-line dramatic closers and fragments

Before:
```
Let that sink in.
Read that again.
That's it. That's the post.
Consistency wins. Period.
Simple as that.
```

Readers notice a line written to be screenshotted. It repeats what the post already said and asks the reader to feel something on cue.

Fix: cut it. If the line holds a point that appears nowhere else, merge it into the paragraph before.

Lint: `stock_phrase` (block) for the stock lines, `dramatic_period` for the one-word closing line, `one_sentence_lines` when the whole post is fragments.

### 4. Sayings that sound deep

Before:
```
The real question is what kind of company you want to be.
At its core, growth is a people problem.
Culture eats strategy for breakfast.
```

An aphorism stands where a claim should be. It sounds wise and gives the reader nothing to check.

Fix: replace it with the specific claim and its evidence, or cut it. Any line that would look good on a slide is a candidate.

Lint: `stock_phrase` has the first line. The rest is judgment.

### 5. Staged run-ups

Before:
```
Here's the thing:
Let's dive in.
Here's what you need to know.
Honestly? I didn't expect this.
The truth is, most teams get this wrong.
Here's why that matters.
```

The sentence announces that a point is coming instead of making it. Readers skip ahead to the point, if they stay at all.

Fix: delete the run-up and start with the point.

Lint: `stock_phrase` and `staged_honestly` block the strongest ones; `staged_runup` scores the milder ones.

### 6. A question answered in the next breath

Before:
```
The result? Churn dropped by half.
Why does this matter? Because buyers compare.
What's the secret? Simple: talk to customers.
```

A fake conversation: the writer asks only so they can answer.

Fix: state the answer: "Churn dropped by half." A question can stay when it is open and the post leaves it open.

Lint: `rhetorical_reveal` (block) for the fragment form in the first and third lines; `question_answered` (score) only for a bare question word answered at once. A longer question with its answer, like the second line, needs a read.

### 7. Arguing with no one

Before:
```
I'm not saying hustle is bad.
To be clear, this isn't a knock on anyone.
Now, some will say this doesn't scale.
```

A defense against an objection nobody raised. It makes the writer sound defensive and adds length.

Fix: delete the defense and keep any real claim inside it.

Lint: `stock_phrase` catches the first line. The rest is judgment.

### 8. Dashes as the default connector

Before:
```
We rebuilt onboarding — and it paid off.
Three weeks – two engineers – one goal.
We shipped it -- finally -- on a Friday.
```

The em dash between clauses is the best-known mark of generated text. Readers who never cared about punctuation now spot this one.

Fix: a period, a comma, a colon or parentheses, or split the sentence. A hyphen inside a number range (10-20) is fine. A spaced or doubled hyphen used as a dash is the same tell in disguise.

Lint: `dash_connector` blocks em dashes, spaced en dashes and a spaced double hyphen; `hyphen_connector` scores a spaced single hyphen between words.

### 9. Chatbot residue

Before:
```
Here's a LinkedIn post you can use:
I hope this helps!
Feel free to adjust the tone.
[Insert customer name]
```

Proof that nobody read the text before it went out. The clearest tell there is, even alone.

Fix: delete it. Fill every placeholder with a real value from the material, or cut the sentence.

Lint: `chatbot_residue` (block).

### 10. Engagement bait

Before:
```
Agree?
Thoughts?
Repost if this resonated ♻️
Follow me for more.
Comment "GUIDE" and I'll send it to you.
```

Richard van der Blom's LinkedIn report found no upside to it, and readers know the formula.

Fix: end on the point; most posts end there. A question is fine when only you could ask it and you want the answers ("If you run close on spreadsheets, how many days does it take?"). A question for the reader added to a post about what you did or learned ("How does your team handle this?") is the same formula, politer.

Lint: `engagement_bait` (block) in the closing paragraph, read past a trailing line of hashtags or mentions; `soft_closer` scores the generic closing questions and `reader_question` a closing question addressed to the reader (English "you", Turkish second person plural). The comment-for-a-resource line is not in the list.

### 11. One sentence per line

Before:
```
I got fired.
On a Monday.
After 6 years.
I went home.
I sat in my car.
I didn't cry.
I made a plan.
Here it is.
```

The format known as broetry. It looks like a hook and reads as one, and the van der Blom report found no upside for it either.

Fix: group related sentences into paragraphs of two to four. One short line can stay as an accent, once in a post.

Lint: `one_sentence_lines` (block) when a post has eight or more lines and four in five are a single short sentence.

### 12. Markdown in a feed

Before:
```
**3 lessons from our Series A:**
## Lesson 1
```

LinkedIn and Instagram print the asterisks and hashes as typed, and bold labels make a post read like a generated article.

Fix: remove the markup and let word order carry the emphasis. Use plain hyphens if a list must stay.

Lint: `markdown_markup` (block). Pass `--markdown` for channels that render it, such as Reddit.

### 13. Stock lines

Before:
```
In today's fast-paced world...
At the end of the day...
In a world where...
Plot twist:
Make no mistake.
Let me be clear.
The uncomfortable truth is...
It's a game-changer.
Unlock your potential and take it to the next level.
```

Phrases readers have seen in a thousand generated posts. They spend the reader's attention on nothing.

Fix: cut them, or say the plain thing in your own words.

Lint: `stock_phrase` (block). The full list is in `scripts/patterns.json`.

## Medium tells

### 14. Overused AI words

Before:
```
delve, crucial, pivotal, landscape, tapestry, testament, robust,
showcase, underscore, vibrant, meticulous, intricate, garner,
enhance, interplay, seamless, leverage, empower, foster, journey,
a key factor, the key takeaway
```

Words models reach for far more often than people do. One in a post is fine. Three read as generated.

Fix: the plain word (important, show, strong, use, help) or, better, the concrete detail the word was hiding. "Key" as an adjective nearly always means important; write that, or cut it.

Lint: `delve` blocks on its own and `stock_phrase` blocks two more of these; `ai_vocabulary` scores the rest. The adjective "key" is judgment.

### 15. Inflated significance

Before:
```
This marks a pivotal moment for our industry.
Data plays a crucial role in every decision.
We're redefining what finance teams can do.
```

A claim of size the facts don't carry, and the reader discounts the whole post for it.

Fix: state what happened, keep the number, and let the reader judge the size.

Lint: `inflated_significance` (score) catches the first two lines. It lists the base verb of the third line but not its "-ing" form, so that line slips through.

### 16. Shallow "-ing" tails

Before:
```
We hired our tenth engineer, highlighting our commitment to quality.
Revenue grew 40%, underscoring the strength of the model.
```

A participle that comments on the sentence instead of adding to it.

Fix: end at the fact. If the comment matters, give it its own sentence with a subject and evidence.

Lint: `ing_tail` (score).

### 17. Sales adjectives

Before:
```
A stunning new dashboard.
Our renowned support team.
The app boasts a breathtaking interface.
```

Brochure words tell the reader what to feel and show nothing.

Fix: name the thing and what it does: "The dashboard shows late invoices first."

Lint: `ai_vocabulary` scores the adjectives; `copula_avoidance` scores the brochure verb in the last line.

### 18. Avoiding "is"

Before:
```
The dashboard serves as a single source of truth.
Our office stands as a hub for the team.
```

An inflated verb dodges the plain one.

Fix: write "is", or a verb that says what happens: "Everyone checks the dashboard first."

Lint: `copula_avoidance` (score).

### 19. Borrowed authority

Before:
```
Studies show that 80% of buyers research online first.
Experts agree that personalization wins.
```

Unnamed studies and experts stand in for a source the writer does not have, and the number is often not in the material at all.

Fix: name the source and the figure from it, or say what you saw yourself. With neither, cut the claim.

Lint: `borrowed_authority` (score).

### 20. Forced triads

Before:
```
Faster, smarter and simpler.
We listen, we learn, and we build.
Clarity, focus, and grit.
```

Three is a model's default rhythm. When every list has three items, the third is usually filler.

Fix: two items, or one concrete one. Keep three when the content has three.

Lint: `triads` (score, once two or more appear).

### 21. Repeated openings

Before:
```
We started with one customer.
We built what they asked for.
We hired when it hurt.
```

Repetition by default rather than by choice reads as a template.

Fix: vary how sentences and paragraphs start, usually by merging two of them. Deliberate repetition can stay when it carries the point.

Lint: `repeated_openings` (score), counted per paragraph.

### 22. Emoji bullets and decorative headings

Before:
```
🚀 Faster onboarding
✅ Fewer errors
👉 Better reports

The Three Pillars Of Growth
```

A growth-hacker format, and a Title Case heading inside a post reads as a generated article.

Fix: write the points as sentences and drop the heading.

Lint: `emoji_bullets` and `title_case_heading` (score). Keycap number emoji used as bullets are not linted.

### 23. Announcement openers

Before:
```
I'm thrilled to announce that...
We're excited to share some big news!
```

Filler that delays the news. Every announcement opens this way, so it says nothing about yours.

Fix: open with the news itself. A person who joined a new job can still say they are happy about it; put the job first.

Lint: `announcement_opener` (scored, English and Turkish).

### 24. Business jargon

Before:
```
navigate challenges, unpack, lean into, double down,
circle back, move the needle, moving forward
```

Meeting-room verbs that stand in for what someone actually did.

Fix: the plain verb (handle, explain, commit, follow up) or the specific action.

Lint: judgment, apart from one stock line in `stock_phrase`.

### 25. False agency

Before:
```
The data tells us customers want speed.
The market rewards focus.
A complaint became a feature.
```

Things do what people did, which hides who decided.

Fix: name who read the data, who paid, who built the fix. If nobody fits, address the reader as "you".

Lint: judgment.

## Weak tells (only in clusters)

### 26. Stacked qualifiers

Before:
```
This could potentially help some teams somewhat.
```

Fix: keep the one qualifier the facts require, or none.

Lint: `stacked_qualifiers` (score).

### 27. Filler adverbs

Before:
```
really, just, literally, genuinely, honestly, truly,
fundamentally, incredibly, absolutely, deeply, actually
```

Emphasis in place of information.

Fix: cut the adverb, or replace it with the fact that makes the point strong.

Lint: `filler_adverb` (score). "Just" and "actually" are left out of the lint because people use them all the time; cut them by ear.

### 28. Passive voice and missing subjects

Before:
```
Mistakes were made, and a decision was reached.
```

Fix: put the actor first: "I hired too fast, and we let two people go in May."

Lint: judgment.

### 29. Recaps and re-explaining

Before:
```
In short, focus on customers.
To sum up: talk to users, ship fast, iterate.
As I mentioned above, onboarding matters.
```

It tells the reader what they read twenty seconds ago.

Fix: cut the recap and end on the last new thing.

Lint: `staged_runup` scores the common recap openers. The rest is judgment.

### 30. Writing about the post

Before:
```
In this post, I'll share 5 lessons from our first year.
Let me walk you through what happened.
```

Fix: start with the first lesson.

Lint: judgment.

### 31. Vague claims, lazy extremes and a distant narrator

Before:
```
The stakes are high.
The implications are significant.
Everyone talks about this. Nobody does it right.
People tend to underestimate onboarding.
```

Big words with nothing behind them, and a narrator watching "people" from a distance.

Fix: name the stake and the number. Replace each lazy extreme (every, always, nobody) with what you counted. Put the reader in the scene: "You will spend more time on onboarding than on the feature."

Lint: judgment.

## Not tells in social copy

- Curly quotes and apostrophes. Phones type them; they mean nothing in a feed.
- Contractions, fragments in casual replies, lowercase, slang, and the odd typo.
- One exclamation mark in a happy post.
- A greeting and a sign-off in an email.
- One short line used once as an accent in an otherwise normal post.
- Anything in the writer's own samples.
