# MOQ LLM Wiki - Schema

This is an LLM-maintained wiki tracking the **Media over QUIC (MOQ)** protocol ecosystem.
It follows the [Karpathy LLM wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f):
a persistent, compounding knowledge artifact maintained by an LLM.

## Three-Layer Architecture

### Layer 1: Raw Sources (`sources/`)
Immutable source documents. Never modified by the LLM.
- `sources/ietf-drafts/` - Downloaded IETF draft text files
- New sources are added here during ingestion

### Layer 2: Wiki (`wiki/`)
LLM-generated and maintained markdown pages with Obsidian-compatible formatting.
- `wiki/index.md` - Content-oriented catalog of all pages
- `wiki/log.md` - Chronological log for the current month; earlier months are in `wiki/log-YYYY-MM.md`
- `wiki/drafts/` - Summary pages for each IETF draft
- `wiki/concepts/` - Protocol concept explainers
- `wiki/people/` - Key contributors and their roles
- `wiki/implementations/` - Implementation tracking
- `wiki/discussions/` - Active discussion summaries (Slack, GitHub, mailing list)
- `wiki/interop/` - Interop testing status and results

### Layer 3: This file (Schema)
Defines conventions, workflows, and structure.

## Conventions

### Obsidian Compatibility
- Use `[[wikilinks]]` for cross-references between wiki pages
- Use YAML frontmatter with `tags`, `date`, `status` fields
- Use `#tags` in body text sparingly
- Keep folder structure shallow (max 2 levels under `wiki/`)
- File names: lowercase, hyphens for spaces (e.g., `moq-transport.md`)

### Page Frontmatter Template
```yaml
---
title: Page Title
tags: [moq, transport, draft]
date: 2026-04-10          # page creation date -- set once, never bumped
last_updated: 2026-04-14  # last substantive edit -- bump on every update
status: current | outdated | archived
---
```

**`last_updated` is what the published site displays.** The Quartz site
(`quartz.config.ts` sets `defaultDateType: "modified"`) renders `last_updated`
as the page's "Updated" date in the header and on the OG social card; `date` is
only the creation date and is not shown. Quartz's own alias list does not
include `last_updated`, so `quartz/plugins/transformers/frontmatter.ts` adds it
— without that patch every page silently displayed its creation date instead.
So a page whose `last_updated` is not bumped will look stale on the site even
after a real update. Never add `updated:`, `modified:`, `lastmod:` or
`last-modified:` as well: Quartz reads those before `last_updated`, so a stale
one freezes the displayed date (the index page showed 2026-11-27 for two weeks
this way). The pre-commit frontmatter check rejects them. There is deliberately **no** reading-time estimate: it was
removed from `ContentMeta` and the OG card because it drifts as pages grow.

### Cross-References
- Link to drafts: `[[moq-transport]]`
- Link to people: `[[alan-frindell]]`
- Link to concepts: `[[publish-subscribe]]`
- Link to implementations: `[[moq-rs]]`

### Log Entry Format (`wiki/log.md`)
Each day entry MUST start with a short heading and a TL;DR block. Long, comma-separated headings that pack PR numbers / contributor names / interop scores into the heading line are an anti-pattern — those details belong in the TL;DR, not the heading.

```
# YYYY-MM-DD — short label

**TL;DR**:
- 1–2 narrative bullets on the most material spec/WG/community events of the day
- **Implementations**: short summary of which open-source repos saw activity and roughly how much (PR# + LOC delta when notable; "all quiet" if none).
- **Interop**: runner score as `pass/fail/skip`, plus brief delta vs prior day or baseline (e.g. "+1 vs Apr 26", "flat third day", "no new run").

**Operation**: Update | Ingest | User query
**Sources**: ...
**Pages updated**: ...
**Key findings**: ...
```

Rules:
- Heading: `# YYYY-MM-DD — <label>`. Use an em dash (`—`) between date and label. Keep the label under ~60 characters and free of PR numbers, contributor names, and interop scores — those go in the TL;DR.
- For multiple entries on the same date, suffix the date with a short parenthetical descriptor: `(supplemental)`, `(deep-dive)`, `(evening)`. Avoid `b` / `c` letter suffixes.
- TL;DR has **2–4 bullets total**. The last two MUST be the bold-prefixed `**Implementations**:` and `**Interop**:` bullets — these are the at-a-glance status snapshot. Skip neither: write "all quiet" / "no new run" rather than omitting.
- Implementations bullet covers the tracked impl repos: `cloudflare/moq-rs`, `video-dev/moq-js`, `moq-dev/moq`, `google/quiche` (moqt), `moqtail/moqtail`, `birneee/quiche_moq`, plus Eyevinn repos and any `moq-wg/*` impls. Use repo short names; cite PR numbers and `+X/−Y` LOC for material merges.
- Each bullet ≤120 characters where possible; PR numbers and concrete numbers (interop scores, LOC) are welcome.
- Keep the existing **Operation** / **Sources** / **Pages updated** / **Key findings** sections below the TL;DR — those are the detail layer.
- Newest entry goes at the top of `log.md` (chronological-reverse, as the file already is).
- `log.md` holds the current month only. After writing an entry, run `python3 -I tools/rotate_log.py`: on the first entry of a new month it moves the previous month to `wiki/log-YYYY-MM.md` and rebuilds the *Earlier months* links under the log's intro. Otherwise it changes nothing. Edit an archived month only to correct an error in it.

### Entity Pages Are Reference, Not Logs
Pages under `implementations/`, `drafts/`, `people/`, `concepts/`, and `interop/` are **stable reference documents**, not rolling changelogs. The chronological, day-by-day record lives in **`wiki/log.md` only** (and, for narrative context, the monthly `discussions/` digests). Do not turn an entity page into a second copy of the log.

The anti-pattern to avoid: a stack of dated `> **YYYY-MM-DD**: …` blockquotes (or `## <date> …` daily headings) prepended to the top of a page, one per update, each packed with PR numbers and LOC deltas. That is the log's job.

**Implementation page structure** (apply the same spirit to other entity pages):
1. **Frontmatter**, then an **at-a-glance metadata block at the top** — bold key/value lines (`**Language**`, `**Maintainer**`, `**GitHub**`, `**Website**`, `**Docs**`, `**Slack**`). This is the first thing a reader should see, not something buried below a log.
2. **Durable reference sections**: Overview, History/timeline (dated *milestones* only), Protocol/versions supported, Packages/components, Interop, Related. Update these in place when a durable fact changes (new draft version shipped, new capability, status change).
3. **A single `# Recent Highlights` section**: a short bulleted list (**aim ≤ 8 bullets**) of durable, still-relevant milestones — not every PR. Lead the section with a pointer such as *"Day-by-day PR/issue history lives in [[log|the wiki log]]; this section keeps only durable milestones."* Refresh this list (fold in a new milestone, drop stale detail) rather than appending a new dated entry each day.

Rules:
- **Never prepend a dated daily blockquote/heading to an entity page during an update.** The daily entry goes in `log.md`; touch the entity page only when a durable fact changed, and edit the relevant section (or the Recent Highlights list) in place.
- Keep the at-a-glance metadata block at the **top** of the page, above the prose sections.
- When distilling an over-long page, preserve every durable reference fact; only collapse the redundant day-by-day churn. `wiki/implementations/moq-dev.md` is the reference template for the target shape.

## Workflows

### Ingest New IETF Draft
1. Download the text file to `sources/ietf-drafts/`
2. Create or update the summary page in `wiki/drafts/`
3. Update entity/concept pages with new information
4. Update `wiki/index.md`
5. Append to `wiki/log.md`

### Ingest Slack Discussion
1. Read recent messages from `#moq` channel in quicdev Slack (channel ID: C046V0QF3CK)
2. Also check `#moq-rs` (C09CG9V7A2Y), `#moq-js` (C09BZ7KH0BZ), `#libquicr` (C08ER7J16BF), `#moq-interop-runner` (C0B2KQLJGN7), `#moq-auth-design-team` (C0C58SLLA6B), including new replies on older threads
   - **Read from the last log entry that actually checked Slack**, not just the last log entry (early in a month it may be in the previous month's archive). The nightly job on mbp1 has no Slack access and writes `Slack: not checked (no Slack access in this run)` in its Sources. Skip such entries so the days they missed are backfilled.
   - If Slack tools are unavailable in a run, write that same `Slack: not checked` line; never describe Slack as quiet when it was not read.
3. Summarize key discussions in `wiki/discussions/`
4. Update relevant entity/concept/interop pages
5. Append to `wiki/log.md`

### Ingest Mailing List
1. Fetch recent threads from https://mailarchive.ietf.org/arch/browse/moq/
2. Look for consensus calls, new proposals, meeting agendas, and weekly GitHub digests
3. Summarize key threads in `wiki/discussions/`
4. Update relevant pages
5. Append to `wiki/log.md`

### Ingest GitHub Activity
1. Check repos under `moq-wg/` org: moq-transport, msf, loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations
2. Check key implementation repos: cloudflare/moq-rs, video-dev/moq-js, moq-dev/moq, google/quiche (quiche/quic/moqt), moqtail/moqtail, birneee/quiche_moq, Eyevinn/moqlivemock, Eyevinn/warp-player, Eyevinn/moqtransport, Eyevinn/locmaf, Eyevinn/locmaf-id
3. Review open issues and recent PRs
4. Update draft summary pages with active issues
5. Append to `wiki/log.md`

### Lint / Maintenance
1. Check for stale pages (status: outdated)
2. Verify cross-references still valid
3. Look for contradictions between pages
4. Identify gaps in coverage

## Key Data Sources

### IETF & Specifications
- **IETF Datatracker (WG + individual drafts)**: https://datatracker.ietf.org/group/moq/documents/
- **Mailing List**: https://mailarchive.ietf.org/arch/browse/moq/ (moq@ietf.org)
- **AI Minutes**: https://ietfminutes.org/minutes/wg/moq.html

### GitHub
- **WG org**: https://github.com/moq-wg/ (moq-transport, msf, loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations)
- **cloudflare/moq-rs**: https://github.com/cloudflare/moq-rs — Rust relay (IETF-aligned fork)
- **video-dev/moq-js**: https://github.com/video-dev/moq-js — JS client (community project)
- **moq-dev/moq**: https://github.com/moq-dev/moq — Luke Curley's moq-lite / Transfork
- **google/quiche MoQT**: https://github.com/google/quiche/tree/main/quiche/quic/moqt — C++ impl (Martin Duke, Victor Vasiliev)
- **moqtail/moqtail**: https://github.com/moqtail/moqtail — MoQT implementation by Zafer Gurel
- **birneee/quiche_moq**: https://github.com/birneee/quiche_moq — Rust impl on Cloudflare quiche crate (Leon Birne)
- **Eyevinn/moqlivemock**: https://github.com/Eyevinn/moqlivemock — Go test app simulating a live MoQ video+audio publisher with bundled subscriber (Tobbe / Eyevinn; mlmtest interop client)
- **Eyevinn/warp-player**: https://github.com/Eyevinn/warp-player — TypeScript player for CMSF media over MoQ using MSE playback (Eyevinn)
- **Eyevinn/moqtransport**: https://github.com/Eyevinn/moqtransport — Go MoQ Transport implementation (Eyevinn)
- **Eyevinn/locmaf** and **Eyevinn/locmaf-id**: https://github.com/Eyevinn/locmaf, https://github.com/Eyevinn/locmaf-id — LOCMAF reference implementation and test vectors, and the LOCMAF Internet-Draft source (Eyevinn)
- **tobbee/moq-llm-wiki**: https://github.com/tobbee/moq-llm-wiki — this wiki; outside contributors file issues and PRs here

### Chat & Community
- **Slack**: `#moq` channel in quicdev workspace (C046V0QF3CK)
- **moq.dev Discord**: https://discord.gg/FCYF3p99mr — community chat run by Luke Curley
- **Interop Runner**: https://englishm.github.io/moq-interop-runner/
- **Interop Guide**: https://doc.moq.dev/concept/standard/interop.html

### Community Resources
- **MoQ Monthly newsletter**: https://buttondown.com/moqmonthly — periodic ecosystem summary by Mike English
- **Demuxed MoQ talks playlist**: https://www.youtube.com/playlist?list=PLiF9acz7G1ppuCCYHjke1p-GSpWNJOdOl
- **Montevideo Tech Summer Camp**: https://montevideotech.dev/ — annual open-source collab including MoQ projects

## Update Workflow

To update the wiki, run Claude Code in this repo and say "update the wiki".
This will trigger a check of all sources:

1. **Slack** - Read latest messages from #moq (and related channels)
2. **GitHub** - Check new issues, PRs, and commits on the moq-wg repos and the implementation repos listed under *Ingest GitHub Activity*: `python3 -I tools/gh_activity.py --since <window start> --comments`.
3. **Mailing List** - Fetch recent threads from the IETF archive: `python3 -I tools/ietf_activity.py --since <window start> --bodies`.
4. **IETF Drafts** - Check datatracker for new draft versions and for meeting materials (slides, minutes, recordings): the same `ietf_activity.py` call.
5. **Interop Runner** - Check latest test results with `python3 -I tools/interop.py diff`, **and** list runner PRs with `gh pr list -R englishm/moq-interop-runner --state merged --limit 20` (the *Interop runner* section of `gh_activity.py` runs it, sorted by merge time).
6. **MoQ Monthly** - Check https://buttondown.com/moqmonthly/archive/ for a new issue.
7. **This wiki's own issues and PRs** - Run both `gh issue list -R tobbee/moq-llm-wiki --state open` and `gh pr list -R tobbee/moq-llm-wiki --state open`; `gh issue list` does not show PRs. The *This wiki* section of `gh_activity.py` lists both. Outside contributors use these to report wrong facts. Check each claim against its source before changing a page. If an open PR changes a page this run would also edit, say so in the log rather than rewriting the same lines on `main`, which leaves the contributor's PR in conflict.

**Write every Sources line from a check made in this run.** A log entry's **Sources** section has one line per source above, saying what was read, over what window and what it found. Never copy a line such as "MoQ Monthly: still #2", "Wiki repo issues: none open" or "no runner PR after #N" from an earlier entry, even when the session still holds that entry's results. Start each source's window where the last entry that actually checked that source ended. A source not checked in this run gets "<source>: not checked". The Dec-14 entry broke this: it said "Wiki repo issues: none open" without checking, while issue #4 had been open for 38 hours.

The update should:
- Add new discussion entries for the current month
- Update draft pages if new versions are published (check both WG and notable individual drafts)
- Update implementation pages **only if a durable fact changed** (version support, a new capability, a status change) — edit the relevant section or the `# Recent Highlights` list **in place**. Do **not** prepend a dated daily blockquote to entity pages (see *Entity Pages Are Reference, Not Logs*); the day-by-day record goes in `log.md`.
- Update interop status if new results are available
- Append all changes to `wiki/log.md` — this is the single home for the chronological, day-by-day record

**Note on drafts**: The Datatracker page lists both adopted WG documents and related individual Internet-Drafts. Track WG documents closely. For individual drafts, focus on those actively discussed or referenced in implementations (e.g., subscribe-rewind, qlog-moq-events, moq-lite, cdn-provisioning, relay-dos, nmsf). Always distinguish WG documents from individual drafts in wiki pages.

## Helper Scripts (`tools/`)

Checked-in helpers for the mechanical part of an update. Use them instead of writing one-off scripts each run. When a source changes its format, fix the helper.

- `python3 -I tools/gh_activity.py --since <ISO time>` — every tracked repository: merges with +/- lines, commits that reached the default branch without a GitHub merge (moq-dev lands PRs through a merge queue that closes them), issues and PRs touched, releases; google/quiche commits under `quiche/quic/moqt`; the runner's last 20 merged PRs and its open PRs; this wiki's open issues and PRs. `--comments` adds the comments and reviews made in the window, for the moq-wg repositories and this wiki; `--only wg,impl,quiche,runner,wiki` narrows it.
- `python3 -I tools/ietf_activity.py --since <ISO time>` — Datatracker revisions of MoQ documents (WG drafts, individual drafts, meeting materials) and the mailing list's messages from the window's start day. `--bodies` prints each message; `ietf_activity.py msg <url>` prints one.
- `python3 -I tools/interop.py diff [OLD NEW]` — the headline numbers for two nightly runs (default: the two newest), every cell that changed, and the remote relays' pass counts. `runs` lists runs and `show [RUN]` summarizes one.
- `python3 -I tools/rotate_log.py` — moves earlier months out of `log.md` (see *Log Entry Format*).
- `node tools/check-frontmatter.mjs <pages>` — the frontmatter check the pre-commit hook runs.

The helpers print `ERROR` for a query that failed and `no activity` for a quiet source, so a failed check never reads as a quiet one. Their repository lists must match the GitHub sections above.

The nightly job runs `scripts/update-wiki.sh` with `scripts/update-prompt.md`; see `scripts/README.md`.

## Focus Areas
- Media-related aspects (codecs, containers, streaming formats)
- Interop between implementations
- Protocol evolution and design decisions
- Active discussions and open questions
