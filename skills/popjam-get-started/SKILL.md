---
name: popjam-get-started
description: First steps with POPJAM after installing the plugin. Checks which POPJAM account is connected, finds the user's earlier campaigns, and helps them pick a first task. Use it when the user has just installed POPJAM, asks how to start with it, or asks what it can do.
license: MIT
metadata:
  author: POPJAM (https://popjam.io)
---

# Get started with POPJAM

Get the user from "installed" to one useful result. Keep it short: two checks, one question, then do the work.

## 1. Check the connection

Call `get_profile`. If the app asks the user to sign in, let them do it and call it again. Then say in one line
which account and organization is connected, so a person with two accounts notices the wrong one.

If the POPJAM tools aren't there at all, say that the skills below still work without an account, and skip to step 3.

## 2. Look for earlier work

Call `list_labs` with `limit` 5. A lab is the workspace of one campaign.

- **There are labs**: name the newest one or two by title and offer to carry on with one
  (`get_campaign_results` shows what it has).
- **There are none**: don't mention labs. Go on.

## 3. Ask what they want first

Offer these as short choices, and ask for the product or website in the same message if you don't know it yet.

| Choice | What you do | Uses credits |
|---|---|---|
| Find out who to advertise to | `define_audiences` from their brief | No |
| Get ad ideas | `generate_ad_concepts` from their brief | No |
| Make one finished ad | `generate_ad_concepts`, then `save_content`, then `generate_media`, then `wait_for_task` | Yes |
| Make a social post | `generate_posts` from their brief, then `wait_for_task` | Yes |
| Build and test a whole campaign | `start_campaign` with their website, about 10 to 15 minutes | Yes |

An ad is paid: it runs from an ad account to an audience. A post is organic: a caption with its media on the
brand's own profiles. Go by what the user wants done with it, and ask when "content" could be either. If
`generate_posts` isn't among the tools, or the user wants a week of posts planned by day, ask `copilot`: PJ makes
posts and plans the social calendar.

Without an account, offer the bundled skills instead: ads and persona tests in this session (`popjam-growth-engine`),
a landing page (`award-landing-page`), brand guidelines (`brand-guideline-extraction`), brand voice
(`writing-style-extraction`), ad sizes and safe zones (`ad-platform-safe-zones`) or copy that sounds human
(`human-writing`).

## 4. Do it

Start with what they picked and show the result. Audiences and ad ideas can take up to five minutes: when a reply has
`working: true`, tell the user it's on its way and follow its `hint` with `wait_for_task`. Don't call the tool again.

Two rules:

- Start nothing that uses credits until the user has picked it.
- If a tool says the account doesn't have enough credits or that the plan doesn't include something, say so in one
  sentence and offer a choice that works. Don't suggest buying anything.

End with one next step that builds on the result, for example making the best idea into a finished ad.
