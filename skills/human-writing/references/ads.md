# Paid ads and the words on their visuals

Read this before writing or fixing an ad: headline, body, button, carousel cards, search assets, and every word that will be printed on an image or shown in a video. For Turkish ads read `turkish-ads.md` as well. Run the lint with `--ad`, and with `--headline` for a headline.

An ad is not a small post. Posts are allowed to tell a story; most real ads name the product and the deal, and stop. Generated ads fail in the opposite direction: they stage a scene, ask a riddle or knock down an objection nobody raised, and the price turns up in the third sentence.

Side by side, generated ads run two to three times longer than the ones brands write themselves, open with a question several times as often, argue with a claim nobody made ("X, not Y"), split the headline into two clipped sentences and end it with a full stop. Those five habits do more damage than any single stock word.

## How to write one

1. **Pick one fact and put it first.** Price, discount, date, size, material, place, what is included. If the reader sees only four words, they should be those four.
2. **Say the product's ordinary name.** "Linen shirt", not "your new summer companion".
3. **Write the headline as one phrase.** It rarely needs a verb and does not need a full stop. "Linen shirts, two for $60" is a headline. "Two shirts. One summer." is a rhythm.
4. **Keep the body short.** One to three sentences, about 15 to 40 words, unless the format or the brand's own ads run longer (LinkedIn, long-copy lead ads, considered purchases). Do not restate the headline.
5. **Say what happens next in the button's own words.** "Book a table", "Get a quote", "Shop now". Do not write a closing line that invites the reader to think, imagine or discover together.
6. **Stop when the facts stop.** Thin facts make a short ad. They never justify an invented number, scene, customer or deadline. Neither does a friendly voice: "the print on the chest", "our softest" and "I just ordered mine" are claims, so write them only when they were given.

## Plain is not flat

Taking the tricks out is half the job. What is often left is a product listing: true, tidy and written by nobody. "Corner sofa with bed function. Explore our range." Readers take that for a machine too, and it sells less than the hook it replaced. Three things put a person back in:

- **Talk as the brand, to the reader.** "We deliver and build it", "you'll see who still owes you". Never the brand in the third person, never a sentence about the ad or the page ("browse the options", "take a closer look").
- **One idea only this brand could run.** A true detail of using the product, a moment of the customer's week in a few words, the brand's own attitude, a dry joke. An offer that is good enough needs nothing else. If a competitor could run the line unchanged, it is not an idea yet.
- **The customer's word, not the brief's.** A brief is notes. Take its facts and leave its wording: "shops", not "retail locations"; "big garden", not "a generously sized outdoor area". A stiff phrase carried over from the brief is the quickest way to sound like a machine. Conditions, study notes and legal lines go last, on a line of their own, in their usual short form.
- **Different ways in.** In a set, one ad says the offer straight and another leads with the idea. The same shape four times is a template.

| Hook machine | Listing | Person |
|---|---|---|
| "Your guests are here. Your sofa isn't ready." | "Corner sofa with bed function" | "Room for the in-laws till Sunday" |
| "Invoicing shouldn't be this hard." | "Invoicing software for small businesses" | "Send the invoice from the van" |
| "What if Monday tasted different?" | "Dark roast coffee beans" | "Strong enough for a Monday" |

If the brand's real ads break one of these on purpose (a two-part slogan, a question format they always use), follow the brand.

## The words on the visual

These are ad copy, so every rule above applies, only harder: people give the picture a second.

- One main line, at most one supporting line, and the real offer or button if there is one. Everything else belongs in the body.
- Write the words in the language of the campaign, spelled exactly as they should be printed, inside quotation marks in the art brief. The model that draws the image copies what it finds in quotation marks, mistakes included.
- No filler labels ("Premium Quality", "Limited Time", "New Arrival") and no made-up badges, ratings or tickers. An empty corner is fine.
- The visual carries the offer; the body explains it. Do not print the same sentence twice.

## The tells, strongest first

| Tell | Generated | Better | Lint rule |
|---|---|---|---|
| Contrast with something nobody said | "A mattress, not a miracle." | "Firm on one side, soft on the other" | `ad_contrast` |
| Drumbeat of negatives | "No forms. No waiting." | "Approved in 10 minutes, online" | `ad_negative_pair` |
| Two clipped fragments | "One bag. Every trip." | "Cabin bag that fits under the seat" | `ad_clipped_headline`, `ad_counted_fragments` |
| Riddle or question as the hook | "What does your kitchen say about you?" | "Fitted kitchens from €3,900" | `ad_question_headline`, `ad_question_opener` |
| Staged scene for "you" | "It's 9 pm. The invoice still isn't sent." | "Send invoices from your phone" | `ad_micro_scene` |
| Answer to an unasked objection | "You don't have to be a designer." | "40 ready-made templates" | `ad_not_required` |
| Performed plain speaking | "In plain English, no fluff." | Cut it | `ad_performed_candour` |
| Same but different | "Same coffee. Different morning." | "Ground this morning, delivered by noon" | `ad_same_different` |

A single `score` finding can be the right line. Several in one ad, or the same one in every ad of a set, is the pattern readers have learned to skip.

## Fixing a draft without breaking it

1. List the facts in the draft: numbers, prices, dates, names, places, conditions, links. They all have to survive with the same meaning.
2. Lint each line. Then read it once as the customer and mark any other line that explains, teases or performs.
3. Rewrite only those lines, each for one named fault. Keep the idea and the warmth of the line and take out the trick. Leave good lines alone. Rewriting everything flattens the brand's voice and adds new tells.
4. Check the new lines against the fact list and the length limits, and lint again. If a line got worse or lost a fact, keep the original.

One round is enough. Text that goes through a model again and again drifts toward the same average voice you are trying to leave.

## What this does not do

It makes copy read as if a person who knows the product wrote it. It does not promise that an AI detector will call it human: detectors are unreliable below about 50 words, which is most ads, and wrong often enough on edited text that no honest tool can guarantee a result. Do not add typos, odd characters or invisible spaces to fool one.
