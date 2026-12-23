---
name: ad-openings
description: Write the opening of an ad or post and other openings that can replace it, and put a spoken video script in order. Use this when you write a hook, a first line or the first seconds of a video, when someone asks for hook variants or alternatives for one ad, and when you plan a creator-style or talking-to-camera video script. It also says which parts of the third-party ad-creative and ugc skills to use and which to skip.
license: MIT
metadata:
  author: POPJAM (https://popjam.io)
  tags: ads, hooks, openings, ugc, video-scripts, copywriting, popjam
---

# Ad openings and spoken scripts

The opening decides whether the rest is read. This skill covers two jobs: other openings for a piece that is already
written, and the order of a spoken video script.

It is a first-party add-on to two third-party skills, kept apart so our rules survive their updates:

- `ad-creative` ([coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), MIT)
- `ugc` ([fal-ai-community/skills](https://github.com/fal-ai-community/skills), MIT)

## What to use from the two skills, and what to skip

| When you | Open | Skip in it |
|---|---|---|
| choose a way to open | `ad-creative/references/hook-system.md`: "Hook Opening Moves" and "The On-Ramp Rule" | the funnel metrics, the production tiers |
| write a headline for a text-led still | `ad-creative/references/awareness-headlines.md` | the delivery format |
| plan a creator-style video | `ugc/references/formats.md` | every `genmedia` command, endpoint and model name |

Both skills were written for an agent that works in a folder with a person beside it. These parts do not apply when
the brief, the brand and the products are already in front of you:

- Do not look for `.agents/product-marketing.md`, `brand.md`, an `inputs/` folder or a learnings file.
- Do not stop and ask for missing inputs. Write from what you have and claim nothing it does not hold.
- Do not make batches, CSV files, roadmaps or review pages unless they were asked for.
- Their character limits and platform numbers can be out of date. The limits in your own instructions win.

## Other openings for one piece

Someone swaps the opening and nothing else changes: the rest of the copy, the picture and the offer stay. That makes
an alternative harder to write than a first line.

1. **Finish the piece first.** Its own opening is the best one you have. Never weaken it to leave room for others.
2. **Name what the opening does** (question, bold claim, relatable scenario, and so on). Every alternative does
   something else. New words for the same move are not an alternative.
3. **Read each alternative together with the sentence after it.** If that sentence answers a question the new opening
   no longer asks, or starts with "that's why" and nothing came before, the alternative fails.
4. **Keep its size.** About the same length, the same language, the same voice. A one-line headline is replaced by a
   one-line headline.
5. **Do not repeat the picture.** When the media already shows the messy desk, an opening that describes the messy
   desk wastes one of the two.
6. **Use only facts you were given.** A shocking number is a good opening only when the number is in the inputs.

Fewer good ones beat a full set. Leave out the one you would not run.

### Worked example

Inputs: a refillable deodorant, case lasts for years, refills are paper, no aluminium. The body after the opening:
"One metal case, paper refills, no aluminium. Click in a new one and go."

First choice (Relatable Scenario): "Six empty deodorants under the sink. Again."

| Alternative | Tactic | Verdict |
|---|---|---|
| "When did you last finish a deodorant without throwing it away?" | Question | Good: the body answers it |
| "This is the last deodorant case you'll buy." | Bold Claim | Good only if "lasts for years" supports it. "One you'll keep for years" is safer |
| "Your deodorant has more plastic in it than product." | Shocking Stat | Out: no input says so |
| "The bathroom bin is full of deodorant sticks again." | Relatable Scenario | Out: the first choice in other words |
| "That's why we made the case out of metal." | Direct Address | Out: nothing comes before it |

## A spoken video script, in order

Write short spoken beats, the way a person talks to one friend. Six beats, in this order (from the `ugc` skill):

1. **Hook**: one concrete tension, problem, result or open question. It is said in the first two seconds.
2. **Context**: why this person cares, or the situation they are in. One sentence.
3. **Product moment**: the product appears and is used. Show it, don't list it.
4. **Proof**: something the viewer can see for themselves, or a fact from the inputs.
5. **Turn**: the objection answered, the before and after, or the benefit nobody expected.
6. **Close**: one next step, or a clean last frame of the product.

Rules that keep it honest and usable:

- **Fit the length.** People speak about 2.5 words a second, so 8 seconds is about 20 words and 15 seconds about 37.
  Under 10 seconds, keep beats 1, 3 and 6 and let the picture do the proof.
- **Let the beats lean on each other.** Beat 2 continues what beat 1 opened. If it starts a sales pitch instead, the
  hook was a trick.
- **Picture, voice and on-screen text say different things.** The picture shows the moment, the voice says the line,
  the text on screen anchors the claim for people with the sound off.
- **Never invent a customer.** A speaker may show the product and say what can be seen. "I've used it for a month" and
  "it cleared my skin" need a real person who said so in the inputs.
- **Replace a claim you can't support with something you can see.** "It goes on clear" instead of "it never stains".

### Worked example (15 seconds, 9:16)

Inputs: the same deodorant. No reviews were given.

| Beat | Picture | Voice | On screen |
|---|---|---|---|
| Hook | Hand sweeps empty plastic sticks off a shelf into a bin | "Every one of these is going in the bin." | |
| Context | Speaker holds up the last stick | "And I'd just buy six more." | |
| Product moment | Metal case, paper refill clicks in | "This one, you keep. You only change the inside." | Refill, don't rebuy |
| Proof | Close-up: the paper refill sleeve | "The refill's paper." | No aluminium |
| Turn | Case dropped in a gym bag | "Same size as the old one." | |
| Close | Product alone on a clean shelf | "Get the case once." | Shop the starter set |

The voice is 37 words, which just fits. "Same size as the old one" is there because the picture shows it. If the picture
doesn't, cut the line.

## Before you finish

- The opening is word for word in the copy, at the start of a headline, a body or the first card.
- No two openings make the same move.
- Every number, result and quote is in the inputs.
- A script read aloud at a normal pace ends inside its length.
