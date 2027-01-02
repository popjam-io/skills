# POPJAM Skills

**Free, open-source agent skills for marketing, ads & creatives**, shared by the [POPJAM.IO](https://popjam.io) team.

These are distilled versions of the pipelines we run in production at POPJAM: ad creative generation, target audience segmentation, reaction simulation with synthetic persona panels, campaign research, landing pages that convert, brand-guideline extraction, writing-style extraction, and ad-platform safe-zone validation. They work in Claude Code and any agent that supports the [Agent Skills](https://agentskills.io) standard (Cursor, Codex, Amp, opencode, …).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## Skills

| Skill | What it does |
|---|---|
| [**popjam-growth-engine**](skills/popjam-growth-engine) | Turn one website URL into tested ad creatives: brand research → audience segments → synthetic persona panel → ad angles → real creatives (image/video/animation) → deterministic engagement simulation → iteration. Ends with a leaderboard of who converts and why. |
| [**popjam-get-started**](skills/popjam-get-started) | First steps after installing the plugin: checks which POPJAM account is connected, finds earlier campaigns, and helps pick a first task. |
| [**award-landing-page**](skills/award-landing-page) | Design and build pages that sell (landing, pricing, waitlist, launch pages). Full deliverable: funnel research, art direction, conversion copywriting, distinctive design & motion, technical SEO, CTA wiring. |
| [**brand-guideline-extraction**](skills/brand-guideline-extraction) | Reverse-engineer a complete brand style guide from a folder of design assets (posts, ads, banners, decks, videos), including a reusable "style prompt block" for on-brand AI image generation. |
| [**writing-style-extraction**](skills/writing-style-extraction) | Reverse-engineer a brand's verbal identity (voice, hooks, structure, CTAs, offer framing, emoji/hashtag policy, formality, language mix) from its existing captions, articles, ad copy and page copy, with a bundled stats script for the numbers and a per-channel "voice prompt block" for on-brand AI copywriting. |
| [**ad-platform-safe-zones**](skills/ad-platform-safe-zones) | Current (source-verified January 2027) safe-zone and canvas specs for ad creatives on Meta, TikTok, YouTube and Google placements, plus a bundled validator that checks finished images and renders overlay proofs. Catches the obsolete numbers everyone still uses — Meta's 9:16 bottom clear zone is now 35%, not 20%, and TikTok's template asks for 660 px, not 484. |
| [**ad-openings**](skills/ad-openings) | Write the opening of an ad and other openings that can replace it without touching the rest, each with a different hook tactic, and put a creator-style video script in order. Says which parts of the `ad-creative` ([coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)) and `ugc` ([fal-ai-community/skills](https://github.com/fal-ai-community/skills)) skills (both MIT) to use with it and which to skip. |
| [**remotion-render-pitfalls**](skills/remotion-render-pitfalls) | Render-breaking [Remotion](https://remotion.dev) mistakes that pass `tsc` + `eslint` but crash at render time. Battle-tested against POPJAM's production render pipeline; useful for any strict Remotion setup. |
| [**art-motion**](skills/art-motion) | Make [Remotion](https://remotion.dev) animations that look painted or drawn: 35 art-style recipes (Van Gogh flow-field strokes, Monet water light, pointillism, ink wash, Bauhaus, pixel art, vaporwave and more) and 8 explainer grammars (kinetic type, Kurzgesagt-style flat, Vox-style collage, whiteboard, keynote UI, finance charts...), plus camera rules that keep a piece from playing like a slideshow. Adapted from [huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) (MIT). |
| [**human-writing**](skills/human-writing) | Write and fix posts, paid ads, captions and short emails so they don't read as AI-written, LinkedIn text posts first (as a person or as a company Page), in English and Turkish. Ads get their own rules (`--ad`) for headlines and the words printed on the visual, and a guide to how native Turkish ads are written. A bundled lint catches the tells readers spot (em dashes between clauses, contrasts with a claim nobody made, stock lines, engagement bait, one sentence per line), the rewrite process keeps every fact, and the writer's own posts override the rules. Adapted from [humanizer](https://github.com/blader/humanizer) and [stop-slop](https://github.com/hardikpandya/stop-slop) (MIT). |

## Install

### With the skills CLI (recommended)

Works with Claude Code, Cursor, Codex, and [every other supported agent](https://skills.sh):

```bash
# Install all skills (interactive picker)
npx skills add popjam-io/skills

# Or install a specific skill
npx skills add popjam-io/skills --skill popjam-growth-engine
```

### Claude Code plugin marketplace

```
/plugin marketplace add popjam-io/skills
/plugin install popjam-skills@popjam
```

Installing the plugin also connects the [POPJAM MCP server](#hosted-mcp-server), so the hosted campaign tools show up in your session (browser sign-in on first use).

For listing the plugin and the server in Anthropic's directory, see [SUBMISSION-CLAUDE.md](SUBMISSION-CLAUDE.md).

### Codex

```bash
codex plugin marketplace add popjam-io/skills
codex plugin add popjam-skills@popjam
```

This installs the skills and connects the [POPJAM MCP server](#hosted-mcp-server). Run `codex mcp login popjam` if
Codex doesn't open the sign-in on its own.

### ChatGPT

The plugin is being submitted to OpenAI's plugin directory. Until it's listed, turn on developer mode in ChatGPT and
add `https://api.popjam.io/mcp` as a connector to use the hosted tools.

The repository is a portable [Agent Plugins](https://agent-plugins.org) package: `plugin.json`, `mcp.json`, `skills/`
and `assets/` at the root, with `.codex-plugin/plugin.json` and `.mcp.json` for tools that read
those instead and for the directory upload.
[SUBMISSION.md](SUBMISSION.md) covers publishing it.

### Versioning

Plugin releases use semantic versioning. Keep the release version identical in
`plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, the
top-level `version` in `.claude-plugin/marketplace.json`, and that
marketplace's `popjam-skills` entry. Bump it on every published release and tag
the commit as `vX.Y.Z`.

The Claude plugin's manifest is `.claude-plugin/plugin.json`; Claude Code loads
the skills from `skills/` and the MCP server from `.mcp.json`. The marketplace
entry carries listing fields only: Anthropic's plugin directory refuses entries
that declare a plugin's skills or servers. Run `claude plugin validate .` before
pushing.

The `1.0.0` in the Agent Plugins schema URLs describes the file format, not the
POPJAM release.
Neither `mcp.json` nor `.mcp.json` has a plugin-version field.

### Manual (any agent)

Copy a skill directory into your agent's skills folder, e.g. for Claude Code:

```bash
git clone https://github.com/popjam-io/skills.git
cp -r skills/skills/popjam-growth-engine ~/.claude/skills/   # personal, all projects
# or into <your-project>/.claude/skills/ for a single project
```

## Hosted MCP server

These skills run POPJAM's pipelines inside your own agent. If you'd rather call POPJAM's managed engine directly, connect the **POPJAM MCP server**: a remote server for generating ad creatives, segmenting target audiences, and simulating reactions with synthetic personas, with supporting campaign research and durable workspace memory.

Installing the plugin above already wires it up. To add it standalone in Claude Code:

```bash
claude mcp add --transport http popjam https://api.popjam.io/mcp
```

For Claude Desktop, claude.ai, Cursor, VS Code, and other clients, add `https://api.popjam.io/mcp` as a remote (streamable-HTTP) MCP server. Authentication is a one-time browser sign-in.

Full tool list and setup guides: **[popjam.io/mcp](https://popjam.io/mcp)**

## Data and privacy

The skills are instructions and helper files that run inside your own agent.
They send nothing to POPJAM: the agent reads the files you point it at and the
public web pages you ask it to research, and everything it writes stays in your
working folder. When **popjam-growth-engine** makes images or video, it uses
the POPJAM server below if you're signed in. It uses Higgsfield only if you have
connected it yourself, and those prompts go to Higgsfield under your own account.

The bundled MCP server is the only part that talks to POPJAM. Once you sign in
with your POPJAM account, each tool call sends its arguments (briefs, website
URLs, ad copy, audience descriptions, and IDs from your POPJAM workspace) to
`https://api.popjam.io/mcp`, and the results it returns come from that
account's workspace. Campaigns, generated media, and simulations started
through it are saved in your workspace and spend its credits. Until you sign
in to the server, nothing is sent to POPJAM.

Privacy policy: [popjam.io/privacy](https://popjam.io/privacy) ·
Terms: [popjam.io/terms](https://popjam.io/terms) ·
Support: [popjam.io/support](https://popjam.io/support)

## Try it

Once installed, just describe the outcome and the skills trigger themselves:

- *"How do I start with POPJAM?"* → **popjam-get-started** checks your account and helps you pick a first task
- *"Make ads for https://yourbrand.com"* → **popjam-growth-engine** runs the full pipeline
- *"Who is my target audience?"* → audience segments + persona panel with evidence
- *"Test this ad concept against our audience"* → persona simulation + scored leaderboard
- *"Build a landing page for our launch on Thursday"* → **award-landing-page**
- *"Extract brand guidelines from ./assets"* → **brand-guideline-extraction**
- *"Figure out our brand voice from these captions and make the ad copy sound like us"* → **writing-style-extraction**
- *"Will this creative get cropped or covered on Reels?"* → **ad-platform-safe-zones** validates it and renders an overlay proof
- *"Give me three other hooks for this ad"* → **ad-openings** writes openings that fit the same spot, each a different way in
- *"Make this product animation look like a moving Van Gogh painting"* → **art-motion**
- *"This LinkedIn post sounds like ChatGPT, make it sound like me"* → **human-writing** rewrites it, keeps every fact, and lints the result

Some phases of the growth engine generate real media. Images and video come from the bundled POPJAM server (or from [Higgsfield](https://higgsfield.ai), if you've connected it), and animations use [Remotion](https://remotion.dev). If none of them is available, the skill still delivers strategy and simulation on text concepts, honestly.

## Repo structure

```
skills/
├── popjam-growth-engine/
│   ├── SKILL.md              # entry point: frontmatter + instructions
│   ├── references/           # per-phase playbooks, loaded on demand
│   ├── scripts/              # deterministic scoring (never let the LLM do math)
│   ├── workflows/            # multi-agent fan-out templates
│   └── evals/                # eval suite the skill was validated against
├── award-landing-page/
├── brand-guideline-extraction/
├── writing-style-extraction/
├── ad-platform-safe-zones/
├── ad-openings/
├── remotion-render-pitfalls/
├── art-motion/
├── human-writing/
└── popjam-get-started/
```

Each skill follows the [Agent Skills specification](https://agentskills.io/specification): a `SKILL.md` with `name` + `description` frontmatter, and progressive disclosure, where references are read only when their phase begins, keeping context lean.

## Why free?

We build [POPJAM](https://popjam.io), an AI marketing platform that runs these same pipelines as a product (brand onboarding from a URL, reusable audiences & persona panels, ad/content generation, persona simulation with scored leaderboards, and campaign iteration), plus a team UI, asset storage, and integrations on top.

These skills are the "run it yourself in your agent" edition. If you'd rather have the whole loop managed for you (or your marketing team doesn't live in a terminal), [try POPJAM](https://popjam.io).

## Contributing

Issues and PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Good contributions: failure cases the skills should handle, new reference playbooks, eval cases, and new marketing/creative skills.

## License

[MIT](LICENSE) © POPJAM
