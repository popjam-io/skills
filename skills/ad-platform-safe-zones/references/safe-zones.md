# Safe Zones & Creative Specs — Paid Social / Display (2025–2027)

The 9:16 zones (Meta, TikTok, YouTube) were checked at the source on 2027-01-02. Everything else was
verified 2026-08-11 against official sources where noted:
Meta Ads Guide (facebook.com/business/ads-guide — live pages fetched directly), Google Ads Help
(support.google.com), TikTok Business Help Center (ads.tiktok.com/help). Items that could not be
confirmed on an official page are marked **unverified — community consensus**.

> **Important change vs. older guides:** Meta's widely-circulated Stories safe zone of
> "250 px top / 340 px bottom" (14% / 20%) is **outdated**. Meta's current official guidance,
> confirmed directly on the live Instagram Stories ads spec page, is **top ~14% / bottom ~35% /
> sides ~6%** — one unified safe zone for Stories and Reels. Design to the stricter 35% bottom.

---

## 1. Quick-reference master table

| Canvas | Placement | Keep clear (safe zone) | Pixel values on that canvas | Source |
|---|---|---|---|---|
| 1080×1920 (9:16) | Meta Stories + Reels (FB & IG) | Top 14%, bottom 35%, sides 6% | Top **269 px**, bottom **672 px**, sides **65 px** each | Meta Ads Guide (official, verified) |
| 1440×2560 (9:16) | Meta Stories + Reels — Meta's recommended render size | Same percentages | Top **358 px**, bottom **896 px**, sides **86 px** each | Meta Ads Guide (official, verified) |
| 1080×1920 (9:16) | Meta Reels ad with a disclaimer | Bottom 40%, the rest as above | Bottom **768 px** | Meta Business Help Center (official, verified 2027-01-02) |
| 1080×1920 (9:16) | TikTok In-Feed | TikTok's In-Feed Standard template | Top **240 px**, bottom **660 px**, left **120 px**, right **120 px**, and right **300 px** from y=840 down | TikTok Business Help Center (official template, verified 2027-01-02) |
| 1080×1920 (9:16) | YouTube vertical ads, Shorts included | Google's Universal Video Ad Safe Zones | Top **288 px**, bottom **672 px**, left **48 px**, right **192 px** | Google PDF (official, verified 2027-01-02) |
| 1080×1080 (1:1) | Meta feed (FB/IG) | No platform UI overlays the image — safe zone not required | Keep ~60–80 px internal padding as craft margin (rule of thumb, not a platform spec) | Meta Ads Guide (official) + community consensus |
| 1200×628 (1.91:1) | Meta feed link ads / right column; Google Demand Gen & Display | No UI overlay; risk is **cropping**, not overlay | Keep logo/text inside center ~80% (≈120 px in from left/right, ≈60 px top/bottom) — rule of thumb | Google Ads Help (sizes official); margin rule — community consensus |

---

## 2. Format 1 — 1080×1080 (1:1 square) · Instagram/Facebook feed

### Official spec status (Meta Ads Guide, verified 2026-08)
- **Meta's recommended feed asset is now 4:5, not 1:1.** Both the Facebook Feed and Instagram
  Feed image ad pages currently recommend **4:5 at 1440×1800 px** (JPG/PNG, max 30 MB).
- 1:1 is still **fully supported**: Instagram Feed supports ratios from 4:5 up to 1.91:1
  (tolerance ±1%), minimum width 500 px (IG) / 600 px (FB). A 1:1 image renders **uncropped and
  without letterboxing** in FB/IG feed — it simply occupies less vertical screen than 4:5.
- Text specs (IG feed): primary text ≤125 characters recommended, headline ≤40, max 30 hashtags.
  FB feed: primary text 50–150 characters, headline ~27.

### How feed UI interacts with the image
- In feed, Meta's UI sits **outside** the creative: page name + "Sponsored" above, primary text
  above the image, CTA bar and like/comment/share row below. **Nothing overlays a 1:1 or 4:5
  feed image**, so no mandatory safe zone exists inside the canvas.
- Practical craft margin: keep logos/text ≥60–80 px from the edges anyway — corners are slightly
  rounded in-app and some surfaces scale the image marginally. *(unverified — community consensus)*

### Cropping / reuse risks for 1:1
- **Instagram profile grid** now crops previews to **3:4** (organic surface; ads unaffected, but
  relevant if the same asset is posted organically). *(widely reported platform change;
  not on an ads-spec page — community consensus)*
- If no 9:16 asset is supplied, Advantage+ placements may auto-place the 1:1 into Stories/Reels
  (centered band with generated/blurred background, caption below) or auto-crop toward 4:5 in
  feed. Always supply the 9:16 separately rather than letting Meta adapt the square.
  *(behavior documented in Meta Advantage+ creative materials; exact rendering varies —
  community consensus)*

### Designer rule
Build feed creative on a **4:5 (1440×1800) master** and derive the 1:1 center crop from it,
not the other way round. Keep price tags, product and logo inside the shared center square so
both crops work.

---

## 3. Format 2 — 1080×1920 (9:16) · Stories & Reels (FB + IG)

### Official Meta safe zone (verified directly on Meta Ads Guide, 2026-08)
Meta's Instagram Stories ads page states: avoid placing key creative elements in
**~14% of the top**, **~35% of the bottom**, and **~6% of each side** of the asset.
Recommended render size on that page: **9:16 at 1440×2560 px** (MP4/MOV/GIF, ≤4 GB,
H.264 + AAC stereo ≥128 kbps, 1 s–60 min).

The same 14% / 35% / 6% figures apply to Facebook Stories, Facebook Reels and Instagram Reels —
Meta now publishes one unified vertical safe zone. (Stories page verified directly; Reels pages
consistently quoted with identical numbers by multiple 2026 spec trackers — treat as official.)

### Converted to pixels

| Canvas | Top clear | Bottom clear | Each side clear | Resulting "live" area |
|---|---|---|---|---|
| 1080×1920 | 269 px (14%) | 672 px (35%) | 65 px (6%) | **950 × 979 px** centered band, from y=269 to y=1248 |
| 1440×2560 | 358 px | 896 px | 86 px | 1268 × 1306 px band, from y=358 to y=1664 |

### What the UI covers
- **Top 14%:** profile photo, account name, "Sponsored" label, (Stories) progress bar.
- **Bottom 35%:** CTA button, primary text/caption, audio attribution, like/comment/share
  engagement stack. This is why the bottom zone is much deeper than the old 20% figure.
- **Right side (Reels):** the action rail (like/comment/share/save icons) hugs the right edge in
  roughly the **lower half** of the frame. Meta's official margin is only the 6% (65 px) side
  strip; in practice the icon stack intrudes about **110–140 px** into the right edge across the
  bottom ~40% of the frame — keep prices/CTAs out of that corner entirely.
  *(6% = official; the 110–140 px rail depth = unverified — community consensus)*

### Reels ads with a disclaimer
Meta asks to leave the **bottom 40%** (768 px on 1080×1920) free of text, logos and other key elements
when a Reels ad carries a disclaimer. *(Meta Business Help Center, verified 2027-01-02)*
The same page says 9:16 video ads in the Instagram feed follow the Stories and Reels zone, and that 1:1
and 4:5 Instagram feed ads should keep their bottom and side edges free of key elements. It names no
number for those.

### Legacy numbers (do not use)
Top 250 px / bottom 340 px (14% / 20%) was Meta's pre-2025 Stories-only guidance. It still
circulates in older templates. The current bottom zone is **almost twice as deep** — creatives
built to the old 340 px line will have CTAs covered in Reels.

### Designer rule
On the 1080×1920 canvas, treat **x: 65–1015, y: 269–1248** as the only area where headline,
price , logo and CTA may live. Background/ambient imagery may bleed
full-frame. Put the logo in the top of the live band (below y=269), never in the bottom third.
Design once for Reels; anything that clears the Reels zone also clears Stories.

---

## 4. Format 3 — 1200×628 (1.91:1 landscape) · FB link ads / Google Demand Gen / Display

### Meta (Facebook link ads / right column)
- 1.91:1 remains **supported** in FB/IG feed (IG feed supported ratio range extends to 191:100 —
  verified on Meta Ads Guide), but Meta's recommendation for feed is now 4:5. Use 1.91:1 where
  it is native: **right column**, search results, and as the link-preview style asset.
- No platform UI overlays the 1.91:1 image; headline/description/CTA render below or beside it.
- Cropping risk: in Advantage+ / multi-placement delivery, a lone 1.91:1 asset can be
  auto-cropped toward 1:1 for feed surfaces — the outer ~25% of each horizontal side is what
  gets sacrificed. Supply 1:1 and 4:5 alongside it. *(unverified — community consensus)*

### Google Demand Gen (official — Google Ads Help, verified 2026-08)
Per "About image assets specifications and ad format guidelines for Demand Gen campaigns":

| Asset | Ratio | Minimum | Recommended | Max file |
|---|---|---|---|---|
| Landscape image | 1.91:1 | **600×314** | **1200×628** | 5 MB |
| Square image | 1:1 | 300×300 | 1200×1200 | 5 MB |
| Portrait image | 4:5 | 480×600 | 960×1200 | 5 MB |
| Vertical image | 9:16 | 600×1067 | 1080×1920 | 5 MB |
| Logo | 1:1 | **128×128** | **1200×1200** | 150 KB |

- Up to 20 image assets per ad.
- **Gmail logo cropping (official):** the logo is masked to a circle in Gmail — ~21.46% of the
  square is cropped (~5.36% at each corner). Keep the logo mark centered with generous padding;
  no text near corners of the logo file.
- For 9:16 images Google refers to its 9:16 video safe-zone standards: the YouTube zone in section 7.

### Google Display — Responsive Display Ads (official, verified 2026-08)
- Landscape image 1.91:1: recommended **1200×628**, minimum **600×314**, max 5120 KB.
- Square image: 1200×1200 rec / 300×300 min.
- Logos: square 1200×1200 rec / 128×128 min; landscape **4:1** logo 1200×300 rec / 512×128 min.
- The current help page contains **no explicit text-overlay percentage rule**. The old
  "text ≤20% of image" figure is retired/absent. Google's standing best practice is minimal or
  no overlaid text because RDA machine-crops images to fit slots. *(the ≤20% figure:
  unverified — community consensus / legacy)*

### Cropping behavior & margins for 1.91:1
- RDA and Demand Gen can render the landscape asset into differently-proportioned slots;
  centered composition survives, edges do not.
- Rule of thumb: keep all text, price and logo inside the **center 80%** of the 1200×628 canvas
  — i.e., ≥120 px in from left/right, ≥60 px from top/bottom — and never rely on edge content.
  *(unverified — community consensus)*

---

## 5. Meta: aspect-ratio coverage per placement (avoid auto-cropping)

Supply this asset set per campaign so no placement is auto-adapted:

| Ratio | Size | Used natively by |
|---|---|---|
| **4:5** | 1440×1800 | FB Feed, IG Feed (Meta's current recommended feed ratio — official, verified) |
| **1:1** | 1440×1440 | IG Search/Explore, FB Marketplace, carousels (carousel cards are 1:1), fallback square |
| **9:16** | 1440×2560 (or 1080×1920) | FB/IG Stories, FB/IG Reels, Audience Network native |
| **1.91:1** | 1200×628 | FB right column, link previews, some search surfaces; also reusable for Google |
| 16:9 | 1920×1080 | FB in-stream video (video campaigns only) |

Placement→ratio mapping beyond the feed/Stories pages is compiled from Meta's placements
documentation and current spec trackers; the 4:5 and 9:16 recommendations are verified official,
the per-surface mapping for right column/search/in-stream is **partially unverified — community
consensus** (Meta's "aspect ratios across placements" help article exists but is JS-gated).

Meta explicitly steers advertisers to **taller ratios (4:5, 9:16)**; square-only campaigns leave
screen real estate unused in feed and get adapted (cropped/extended) in vertical placements.

---

## 6. TikTok 9:16 safe zone

- **Source (official, verified 2027-01-02):** the "TikTok Auction In-Feed Ads" help article says the safe
  zone depends on the dimension, the caption length and any additional formats, and links **downloadable
  template files**. The margins are printed on the templates.
- In-feed spec: 9:16 vertical recommended, ≥540×960 px; advertiser profile image: keep the key element
  within the center 66×66 px of the 98×98 px file.

### Standard in-feed ad (`In-Feed-Standard Version LTR.zip`)
Printed on a 720×1280 frame. Multiply by 1.5 for 1080×1920.

| Edge | Template (720×1280) | 1080×1920 |
|---|---|---|
| Top | 160 | **240 px** |
| Bottom | 440 | **660 px** |
| Left, right | 80 | **120 px** |
| Right, in the lower 720 | 80 + 120 = 200 | **300 px from y=840 down** |

The live area is an **L**: x 120–960 from y=240 to y=840, then x 120–780 down to y=1260. The step on the
right is the button column (profile, like, comment, share). The Arabic (RTL) template mirrors it.

### Ad with a product link (`In-Feed with Anchor-Standard LTR.zip`)
Printed on a 540×960 frame for one to four lines of caption. Multiply by 2 for 1080×1920: top 252 px, sides
120 px, right 240 px from y=360 down, and a bottom zone that grows with the caption.

| Lines of caption | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Bottom clear | 812 px | 878 px | 946 px | 1014 px |

The bundled checker uses the standard template. Check an ad with a product link against these numbers with
your own boxes.

### Old numbers (do not use)
Top 130 / bottom 484 / left 44 / right 140 px is what most guides repeat, and what this skill used until
January 2027. It is smaller than TikTok's template on every edge, so text that passes it can still be covered.

---

## 7. YouTube 9:16 safe zone

Google's "Universal Video Ad Safe Zones" PDF prints one vertical zone for every screen, format and campaign
type, Shorts included, in pixels on 1080×1920: **top 288, bottom 672, left 48, right 192**. The live area is
x 48–888, y 288–1248. *(official, verified 2027-01-02)*

---

## 8. One master for every platform

The strictest number on each edge: **top 288** (YouTube), **bottom 672** (Meta, YouTube), **left 120**
(TikTok), **right 192** (YouTube), and **right 300 from y=840 down** (TikTok). No platform is the strictest on
every edge. The live area is x 120–888, y 288–1248, but only x 120–780 below y=840. The largest plain box
that is clear at every height is x 120–780, y 288–1248 (660×960 px).

---

## 9. Rules of thumb for designers

1. **One vertical master, strictest zone wins.** Design 9:16 at 1080×1920 with all copy, prices,
   logo, CTA inside **x: 120–888, y: 288–1248, and left of x=780 below y=840** (section 8). That single
   file clears IG/FB Stories, Reels, TikTok and YouTube Shorts.
2. **Feed master is 4:5, square is a crop.** Compose at 1440×1800 with critical elements in the
   center 1440×1440; export 1:1 from the same file.
3. **Never letterbox manually.** Don't bake black/white bars or fake UI into any asset — Meta
   rejects or down-ranks creatives that simulate platform UI, and baked bars break auto-placement.
4. **Logo discipline:** logo in the top of the live band on vertical formats (just below the 14%
   line); on 1.91:1 keep it ≥120 px from edges; deliver a separate 1200×1200 logo file with the
   mark centered at ~60% of canvas width so Gmail's circular mask never clips it.
5. **Bottom third of vertical = background only.** Price bubbles  must sit
   in the middle band — the bottom 672 px will be covered by caption + CTA + engagement UI.
6. **Ship the full ratio set** (4:5, 1:1, 9:16, 1.91:1) on every Meta campaign so Advantage+
   never auto-crops; on Google Demand Gen ship 1.91:1 + 1:1 + 4:5 (+9:16 for Shorts) at the
   recommended sizes above.
7. **Check before launch:** Meta Ads Manager's safe-zone overlay ("Safe Zone Guardrail") on every
   vertical creative; TikTok's downloadable template overlaid in Figma/Photoshop.

---

## 10. Sources

**Official (9:16 zones, opened 2027-01-02):**
- TikTok Business Help Center, Auction In-Feed Ads, safe-zone template downloads:
  ads.tiktok.com/help/article/tiktok-auction-in-feed-ads
- Google, Universal Video Ad Safe Zones (PDF):
  services.google.com/fh/files/misc/universalsafezones-youtube.pdf
- Meta Ads Guide, Instagram Stories ads (14% / 35% / 6%):
  facebook.com/business/ads-guide/video/instagram-story
- Meta Business Help Center, text overlays and the safe zone (40% with a disclaimer):
  facebook.com/business/help/980593475366490

**Official (fetched directly, 2026-08-11):**
- Meta Ads Guide — Instagram Stories ads (9:16, 1440×2560; top 14% / bottom 35% / sides 6%):
  facebook.com/business/ads-guide/video/instagram-story
- Meta Ads Guide — Instagram Feed image ads (4:5, 1440×1800; ratios to 191:100; min width 500):
  facebook.com/business/ads-guide/image/instagram-feed
- Meta Ads Guide — Facebook Feed image ads (4:5, 1440×1800; min width 600):
  facebook.com/business/ads-guide/image/facebook-feed
- Google Ads Help — Demand Gen image asset specs (1.91:1 1200×628/600×314; logo 1200×1200/128×128;
  Gmail circular crop ~21.46%): support.google.com/google-ads/answer/17140672
- Google Ads Help — Responsive display ads asset specs (1.91:1 1200×628/600×314; logos 1:1 and 4:1):
  support.google.com/google-ads/answer/7005917
- TikTok Business Help Center — Auction In-Feed Ads (safe-zone template downloads; ≥540×960 9:16;
  caption-length dependency): ads.tiktok.com/help/article/tiktok-auction-in-feed-ads

**Secondary (cross-checks; used only for community-consensus items):**
- adnabu.com, billo.app, lucidmedia.co.nz, solidlabs.com, adsuploader.com — Meta unified safe
  zone pixel conversions and Reels rail depth
- zeely.ai, adrate.io, recharm.com, houseofmarketers.com — the old TikTok 130/484/44/140 px figures, which
  TikTok's template does not support
