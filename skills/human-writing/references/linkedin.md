# LinkedIn text posts

How to write a LinkedIn post with no image or video that a person would have written, in two modes: a person on their own profile, and a company on its Page. Read SKILL.md's rules first; this file adds what is specific to LinkedIn.

## What the data says

- **AuthoredUp:** LinkedIn cuts a post at "see more" after about 140 characters on mobile and about 210 on desktop. In their analysis, posts of 1,301 to 2,500 characters got about 27% more engagement than posts under 400.
- **Richard van der Blom's LinkedIn algorithm report:** posts without hashtags did 5 to 10% better; saves matter; 34% of top posts were under 600 characters. Text-only posts on personal profiles get about 1.07x the average reach and 0.78x the average engagement. There is no penalty for an external link, or for AI assistance as such. Engagement bait and one sentence per line (broetry) have no upside.

Read together, these say four things:

1. The first 140 characters decide whether anyone reads the rest, so they have to stand alone.
2. Length follows the point. A long post does well when it is a real story with facts; a third of the top posts are short observations. Padding a short point to reach a band only adds words readers skip.
3. A text-only post reaches about as many people as any other post but gets fewer reactions, so it has to earn them with substance. A post worth saving (a number, a decision with its reason, something the reader can reuse) is the goal.
4. The algorithm does not punish AI help as such. Readers do, when the post reads as generated. That is what this skill is for.

## Two modes

### A person on their own profile

- First person singular. The writer is "I", their company is "we", the reader is "you".
- Give their role or title only if the material gives it. Never invent a backstory, a hardship, a customer, a quote, a number or a feeling they did not mention.
- Sound like the writer explaining a decision to a peer in their field: concrete, a little informal, sure of what they know, open about what they don't.
- Opinions belong to the writer and can be firm. Hedge only where the facts are uncertain.
- With a few of their real posts, run the lint with `--samples` and match their habits (SKILL.md, "Their voice beats these rules").

### A company Page

- The brand speaks as "we" and talks to "you". Write as the people who work there, since they are the ones posting.
- Stay specific: the feature's name, what changed, for whom, the number from the material, when it is available, what it costs.
- Skip the corporate announcement voice: no feelings about the news (thrilled, excited, proud), no superlatives, no claim the facts can't carry.
- Name a customer or a person only when the material says you may. Credit your own team by first name when the material names them.
- Page posts are usually shorter than personal stories: an announcement rarely needs more than 300 to 900 characters.

## The first 140 characters

On a phone, readers see roughly the first 140 characters and a "see more" link. That opening has to make sense alone and make the reader want the rest. Open with the news, the number or the most concrete detail you have.

Before (openers that spend the 140 characters on nothing):
```
I've been thinking a lot about this lately.
I almost didn't post this.
Unpopular opinion: 👇
I'm thrilled to announce some big news!
```

After (openers that carry the post):
```
I listened to the recordings of 40 deals we lost in Q3.
In March we lost our largest customer, 18% of our revenue.
Starting today, our app matches purchase orders to invoices for you.
```

Check it: paste the post into a counter and read the first 140 characters on their own. If they end mid-thought in a way that makes no sense, move the point earlier.

## Length by purpose

| What the post does | Length in characters |
|---|---|
| A sharp observation, one number, one decision | about 400 to 600 |
| A story with a lesson | about 1,300 to 2,000 |
| A Page announcement | about 300 to 900 |
| Hard limit | 3,000 (LinkedIn's maximum) |

Write the length the point needs and stop when the facts run out. The story example below is 1,274 characters, just under its band, because that is where its facts end.

## Paragraphs

- Two to four sentences each, with a blank line between paragraphs. LinkedIn shows the blank lines, and short paragraphs read well on a phone.
- One single-line paragraph is fine as an accent, once. A post made of single lines is broetry.
- No markdown: LinkedIn prints asterisks and hashes as typed. Unicode bold or italic letters are out too, because screen readers read them as symbols and search does not match them.
- A list is fine when the content is a list (steps, three prices). Use plain hyphens and full sentences, not emoji.

## Hashtags, tags and links

- No hashtags by default. If the writer's own posts use them, use their tags at their rate, at the end, and only ones that name the topic.
- Tag a person or a company only when they appear in the post and would want to be tagged. Tagging for reach reads as bait.
- Put a link in the post when it helps the reader, usually at the end. The van der Blom report found no penalty for an external link as such.

## Closers

End on the point: the last fact, the decision, or the thing the reader can reuse. A closing question works when it is specific to this post and you want the answers, because the answers are useful to you and to other readers. Added to every post out of habit ("How does your team handle this?"), it reads as a bid for comments.

Before (closers to cut):
```
Agree?
Thoughts? 👇
What do you think?
Follow me for more insights like this.
Repost to help your network ♻️
```

After (closers that belong to their post):
```
If you sell B2B software with a free plan, what share of your free users ends up paying?
PO matching is included in every paid plan at no extra cost.
```

## What not to do

- Invent anything: a story, a quote, a client, a number, a lesson the writer did not draw.
- Write one sentence per line, or end on a one-line moral.
- Open with how you feel about the news before the news.
- Add a wall of hashtags, emoji bullets, or bold made of Unicode letters.
- Ask for likes, comments, reposts or follows.
- Use a contrast with a claim nobody made to sound insightful.

## Three complete examples

Each example lists the facts, then the generated draft, then the rewrite. Every fact in the draft survives in the rewrite unless the notes say it was cut on purpose, and the rewrite adds nothing the draft did not contain.

### 1. A person: a sharp observation

A founder of a B2B software company, writing on their own profile. Facts: 40 recorded calls from deals lost in Q3; in 31, the buyer asked about price in the first ten minutes, and the team answered "it depends"; the founder kept prices off the slides to hear the buyer's needs first; since October the three plan prices are on the first slide of every demo; demo-to-trial went from 22% to 29%.

Before:
```
Pricing transparency isn't just a nice-to-have — it's a game-changer. 💡

I recently did a deep dive into 40 recorded calls from deals we lost in Q3.

The result?

31 of 40 prospects asked about pricing in the first 10 minutes.

And we said "it depends." 🤦‍♂️

I used to keep pricing off the slides so I could understand their needs first.

So we made a change.

Since October, our 3 plan prices are on slide one of every demo.

Demo-to-trial: 22% → 29%.

Transparency wins. Every. Single. Time.

What do you think? Do you share pricing upfront?

#Sales #SaaS #Pricing #B2B #Founders
```

After:
```
I listened to the recordings of 40 deals we lost in Q3. In 31 of them, the buyer asked about price in the first ten minutes, and we answered "it depends".

Since October, our three plan prices sit on the first slide of every demo. Demo-to-trial went from 22% to 29%.

I had kept prices off the slides so I could hear the buyer's needs first. Most of our buyers wanted to hear the price first.
```

Notes: 392 characters. The first 140 carry the finding. The moral, the generic question, the emoji and the hashtags went; the last paragraph states the founder's own reason and what the numbers said about it, which is the point the moral was reaching for.

### 2. A person: a story with a lesson

A founder of a B2B finance tool, writing on their own profile. Facts: the largest customer, a logistics company, three years, 18% of revenue, left in March; the founder was devastated; a CSV export bug broke their month-end close in January and February; fixed within a week both times; handled like any other engineering ticket; nobody called them, and they read about the fix in the release notes like every other customer; the finance lead's quote from the exit call; the founder had thought fixing bugs fast was enough; in April, month-end-close bugs became P1 with a 24-hour fix, the account owner calls the same day, and the founder reads every P1 ticket on Mondays; five such bugs since April, all fixed within 24 hours, all five customers called the same day; the account was not won back.

Before:
```
Losing our biggest customer was the best thing that ever happened to us. 💔➡️💪

Let me explain.

In March, our largest customer walked away.

A logistics company. 3 years together. 18% of our revenue. Gone.

I was devastated.

Here's what nobody tells you about churn:

It's never about the bug. It's about the trust.

Our CSV export broke their month-end close. Twice. January and February.

We fixed it within a week both times.

But we treated it like any other engineering ticket.

Nobody called them.

They read about the fix in our release notes like every other customer.

In the exit call, their finance lead said it best: "We didn't leave because of the bug. We left because we found out about the fix from a changelog."

Read that again.

I always thought fixing bugs fast was enough.

So in April, we changed everything:

✅ Any bug that touches a customer's month-end close is now a P1, fixed within 24 hours
✅ The account owner calls the customer the same day
✅ I personally read every P1 ticket on Mondays

Since April: 5 bugs like this. All fixed in under 24 hours. All 5 customers called the same day.

Did we win the logistics account back? No.

But we'll never lose another customer to silence.

The lesson? Customers forgive bugs. They don't forgive silence.

Agree? ♻️ Repost to help another founder.

#CustomerSuccess #SaaS #Churn #Leadership #StartupLife
```

After:
```
In March we lost our largest customer. They were a logistics company, they had been with us for three years, and they were 18% of our revenue. I was devastated.

Their finance lead told me why in the exit call: "We didn't leave because of the bug. We left because we found out about the fix from a changelog."

The bug was in our CSV export, and it broke their month-end close twice, in January and again in February. Both times we fixed it within a week. Both times we handled it like any other engineering ticket: nobody called them, and they read about the fix in our release notes along with every other customer.

I had always thought that fixing bugs fast was enough. We fixed theirs within a week, twice, and lost them anyway.

We changed how we handle that kind of bug in April. Any bug that touches a customer's month-end close is now a P1, and we fix it within 24 hours. The account owner calls the customer the same day. On Mondays I read every P1 ticket myself.

Since April we have had five bugs like that. All five were fixed within 24 hours, and all five customers got a call the same day.

We did not win the logistics account back. If you run customer success at a B2B company, who calls the customer when a bug lands in their month-end close, and how soon?
```

Notes: 1,274 characters. The finance lead's quote keeps its contrast because it is a real quote: a watched shape inside a quote stays. Cut on purpose: the opening boast, the promise never to lose another customer to silence, and the moral, none of which is a fact. The emoji checklist became three plain sentences.

### 3. A company Page: an announcement

A B2B accounts-payable app announcing a feature on its Page. Facts: PO matching launches today; it matches purchase orders to invoices, including POs exported as PDFs from any ERP; in the beta, 41 finance teams ran over 12,400 invoices through it; 89% matched with no one touching them; anything unmatched goes to a review queue that shows the line and the reason; included in all paid plans at no extra cost.

Before:
```
🚀 Big news! We're thrilled to announce our latest game-changing feature: PO Matching! 🎉

In today's fast-paced business landscape, finance teams are drowning in manual work. That's where we come in.

Our cutting-edge AI seamlessly matches your purchase orders to invoices — even PDF POs exported from any ERP — so you can focus on what truly matters.

✨ 89% of invoices matched automatically in beta
✨ Anything we can't match lands in a review queue with the line and the reason
✨ Included in all paid plans at no extra cost

During our beta, 41 finance teams matched over 12,400 invoices. The results speak for themselves.

It's not just automation. It's peace of mind.

Ready to transform your AP process? Drop a comment below or DM us to learn more! 👇

#AccountsPayable #Finance #Automation #AI #FinTech #Innovation
```

After:
```
Starting today, our app matches purchase orders to invoices for you, including POs exported as PDFs from any ERP.

In the beta, 41 finance teams ran over 12,400 invoices through it, and 89% matched without anyone touching them. Anything we can't match goes to a review queue that shows which line is off and why.

PO matching is included in every paid plan at no extra cost.
```

Notes: 374 characters, in the Page's "we". The first sentence is the news. The drowning-in-work scene, the claims about AI and peace of mind, and the call to comment went, because none of them is a fact. If the material had a link to the help article, it would go at the end.
