# POPJAM in the ChatGPT and Codex plugin directory

How to publish this repository at [platform.openai.com/plugins](https://platform.openai.com/plugins).
The listing text, starter prompts, icons, sign-in settings, review cases and release notes all live in
the package and are filled in when the ZIP is uploaded. This file doesn't repeat them: change the
package, then upload it again.

| What | Where |
|---|---|
| Listing text, links, icons, starter prompts | `.codex-plugin/plugin.json` → `interface` |
| Five positive and three negative review cases | `.codex-plugin/plugin.json` → `extensions.com.openai.review` |
| Release notes | `.codex-plugin/plugin.json` → `extensions.com.openai.publication` |
| First-run setup | `skills/popjam-get-started` |
| Server URL and OAuth endpoints | `.mcp.json` |
| Icons (square PNG, PJ app icon) | `assets/` |

## Why the ZIP uses the Codex format

OpenAI accepts two layouts: the portable one (root `plugin.json` and `mcp.json`) and the Codex one
(`.codex-plugin/plugin.json` and `.mcp.json`). Both need an `extensions` block with the sign-in settings
on the server. Codex 0.178.0 drops a server from the root `mcp.json` when it has any `extensions`, without
an error, and reads the same block in `.mcp.json` fine (checked 2026-12-16). So:

- the **ZIP** has the Codex layout only;
- the **root `mcp.json`** stays without `extensions`, because Codex reads it when someone installs from
  GitHub;
- the root `plugin.json` repeats the `interface` block, so keep the two the same.

For Anthropic's directory, see [SUBMISSION-CLAUDE.md](SUBMISSION-CLAUDE.md).

## Limits worth knowing

- `shortDescription` at most 30 characters, starter prompts at most three of 128 characters each.
- `category` must be one of the dashboard's own names. "Marketing" isn't one; we use Creativity.
- No prices, plans, discounts or upgrade offers in the listing or in what the tools return. Digital
  subscriptions and credits can't be sold through a plugin. A tool may say that the account's plan
  doesn't include something.
- No lifecycle hooks and no `.app.json` in the ZIP.
- Never put reviewer credentials or reviewer instructions in the package. They go in the portal.

## Before uploading

1. Deploy the backend first. OpenAI scans the live server, so it has to be the version you want reviewed.
2. Set the same version everywhere (see README, Versioning) and run `claude plugin validate .`.
3. Build the ZIP from a clean checkout:

   ```bash
   git archive --format=zip --output=../popjam-plugin.zip HEAD .codex-plugin .mcp.json assets skills LICENSE
   ```

## In the portal

You need the organization owner role or Apps Management write access, a verified **POPJAM OÜ**
business identity, and a project with **global data residency**.

1. **Upload plugin** and choose the ZIP. Fix anything the checks report in the package and upload again.
2. **Connect the server.** The portal shows a domain token. Set `OPENAI_APPS_CHALLENGE_TOKEN` to it on
   the production API, deploy, and check that
   `https://api.popjam.io/.well-known/openai-apps-challenge` returns only that token. Then finish the
   OAuth sign-in with the review account.
3. **Check the scanned tools.** The review account needs social publishing switched on, or its tools are
   missing from the scan. The expected names and hints are pinned by `tests/test_mcp_server.py` in the
   backend.
4. **Review details.** Enter the reviewer account and add the demo video link if it isn't in the package yet.
5. **Submit for review** once the skill scans are done (they can take up to two hours).

## The review account

One email-and-password account made for this review. It must:

- sign in without MFA, email codes or any setup step;
- belong to an active POPJAM organization with enough credits for one image ad;
- hold at least one finished sample campaign with audiences, ads and simulated reactions, because
  review case 4 reads it and case 5 saves into it;
- contain no customer data.

Cases 1 to 3 save nothing. Case 5 spends credits for one image.

## The demo video

Required for review. It shows ChatGPT with the plugin connected: the sign-in and the review cases. Host
it where a reviewer can open it without an account, and put the link in the portal or in
`review.demo_recording_url`.

ChatGPT decides itself whether to ask before case 5 saves the ad and starts its image. On 2026-12-16 it
didn't ask, so say that in the video and in the reviewer's sign-in steps.

## After it is published

- **Server changes** are picked up on their own: OpenAI scans the live server every day.
- **Listing, icon or skill changes** need a new version and a new ZIP.

## Trying it in ChatGPT before review

Turn on developer mode in ChatGPT and add `https://api.popjam.io/mcp` as a connector.
