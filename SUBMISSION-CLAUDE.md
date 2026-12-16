# POPJAM Claude Directory Submission

Copy-and-paste source for listing POPJAM in Anthropic's directory. There are
two submissions, both made at [claude.ai/directory/manage](https://claude.ai/directory/manage)
by an owner of the POPJAM organization on a paid Claude plan:

1. **Plugin bundle**: this repository, which packages the skills and points at
   the hosted MCP server.
2. **MCP connector**: the hosted server itself. Anthropic asks for it even when
   a plugin already references it; it gives us the connector's listing,
   dashboard and auth settings. Pair the two listings once both exist.

For the ChatGPT and Codex submission, see [SUBMISSION.md](SUBMISSION.md).

## 1. Plugin bundle

- **Submit new → Plugin bundle**
- **Repository:** `popjam-io/skills`, plugin at the repository root, branch
  `main`. New commits on `main` are picked up and scanned again.
- Before validating in the portal, run `claude plugin validate .` from a clean
  checkout. It must print `Validation passed`.

The manifest is `.claude-plugin/plugin.json`. It carries the listing fields the
directory reads (icon, documentation, support, privacy policy and terms URLs);
the marketplace entry must not repeat them or declare skills or servers.

### Listing icon

The PJ app icon (1024 px square PNG) sits next to the manifest. The directory
takes the icon only once, the first time the plugin is saved or submitted, so
confirm it in the portal's preview before the first save.

### Bundled scripts need a Verified organization

Four skills ship Python helpers: `popjam-growth-engine` (scoring),
`writing-style-extraction` (text statistics), `brand-guideline-extraction`
(palette and video-frame extraction) and `ad-platform-safe-zones` (validator).
The directory accepts scripts only from Verified organizations, so the portal
blocks the plugin while POPJAM is not Verified.

To ask for it: **Submissions → Help and appeals → Request verified**. It needs
a paid plan and a proven `popjam.io` domain, and a person at Anthropic decides.
Don't work around the check by moving the scripts into Markdown code blocks:
the rule is about shipping code that runs on users' machines, and reviewers
read the plugin.

### Data handling answers

- **Skills:** run inside the user's agent and send nothing to POPJAM. They read
  local files the user names and public web pages the user asks to research,
  and write only to the working folder.
- **Media:** `popjam-growth-engine` makes media through the POPJAM server when
  the user is signed in, and through Higgsfield only when the user has connected
  it themselves.
- **POPJAM MCP server** (`https://api.popjam.io/mcp`, OAuth sign-in): tool
  arguments (briefs, URLs, ad copy, audience descriptions, workspace IDs) go to
  POPJAM and results come from the user's own workspace. Campaigns, media and
  simulations are stored there and spend its credits.
- Privacy policy: https://popjam.io/privacy · Terms: https://popjam.io/terms ·
  Support: https://popjam.io/support

## 2. MCP connector

- **Submit new → MCP connector**
- **Server URL:** `https://api.popjam.io/mcp` (one URL for every user)
- **Name:** POPJAM
- **One-liner** (200 characters max): Generate ad creatives, segment target
  audiences, and simulate how synthetic personas react before you spend on ads.
- **Description** (2,000 characters max): POPJAM is an AI marketing platform.
  Connect your POPJAM account to turn a campaign brief or a public website into
  target audience segments and ready-to-run ad creatives, then simulate how
  synthetic personas in those audiences react, to learn who engages and why
  before launch. From Claude you can research a market, draft audiences and ad
  concepts, start full campaigns, render images, videos, animations and
  carousels, follow background tasks, read your labs and brand learnings, ask
  PJ (POPJAM's AI) to work in your workspace, plan social posts, and manage the
  campaigns POPJAM runs on your connected ad accounts. Campaigns, media
  generation and simulations use your POPJAM workspace and credit balance.
- **Category:** Marketing
- **Documentation:** https://popjam.io/mcp
- **Privacy policy:** https://popjam.io/privacy
- **Support:** https://popjam.io/support
- **Icon:** the same PJ app icon as the plugin listing
- **Company:** POPJAM OÜ, https://popjam.io
- **Before connecting, users need:** a POPJAM account (sign up at popjam.io).
  Generation and campaigns spend credits; social tools need a paid plan;
  managed campaigns need a connected ad account.
- **Reads and writes:** both. Every tool declares `readOnlyHint` and
  `destructiveHint` (pinned by `tests/test_mcp_server.py` in the backend), and
  each has a title.
- **Authentication:** required. OAuth 2.0 through POPJAM's sign-in; Claude's
  custom-connector flow already works against production.
- **Test & launch:** add the server as a custom connector in Claude and run
  each tool once. Never put credentials in the portal: if the listing goes to
  Verified review, a reviewer asks for test access by email. Use a dedicated
  account with credits and no customer data, as in SUBMISSION.md.

### Compliance acknowledgments to read carefully

**Ask Anthropic before submitting.** Its directory policy lists connectors that
generate images, video or audio with AI, and connectors that move money, as not
accepted. POPJAM's media tools fall under the first. Write to
mcp-review@anthropic.com and get an answer in writing before filling in the
form. The server already works in Claude as a custom connector, with or without
a listing.

All seven are required. Three apply directly to POPJAM:

- **Financial transactions:** tools spend POPJAM credits, and the managed
  campaign tools prepare, start, pause and switch ads on the user's connected
  ad accounts, which spends their ad budget. A campaign starts only after a
  person allowed to approve spend confirms it. PJ shows no plans and takes no
  payments here.
- **AI media generation:** `generate_image`, `generate_video`,
  `generate_animation` and `generate_carousel` create media.
- **Conversation data collection:** `copilot` keeps its conversation history
  per lab in the user's workspace.

After both listings exist, pair the connector with the plugin from the
connector's page.
