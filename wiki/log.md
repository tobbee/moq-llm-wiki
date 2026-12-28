---
title: Wiki Log
tags: [log, maintenance]
date: 2026-04-14
last_updated: 2026-12-28
status: current
---

Chronological record of all ingestions, queries, and maintenance operations.

**Earlier months**: [[log-2026-11|November 2026]] · [[log-2026-10|October 2026]] · [[log-2026-09|September 2026]] · [[log-2026-08|August 2026]] · [[log-2026-07|July 2026]] · [[log-2026-06|June 2026]] · [[log-2026-05|May 2026]] · [[log-2026-04|April 2026]]

# 2026-12-28 — moq-dev opens 0.23; moq-lite-08 redesigned

**TL;DR**:
- WG still on holiday: a reply on publisher loss (#2087) and an ALPN comment on the IANA cleanup (#2096).
- moq-dev's draft source now describes a redesigned, unpublished moq-lite-08 (#14716), planned for 0.23.
- **Implementations**: moq-dev 377 merges; moqlivemock #188–#192 (+672/−44); moqtail #528/#529 (+789/−106); others quiet.
- **Interop**: Dec-28 = 427/352/52 of 851 (50.2%), flat vs Dec-26; 22 cells fail only on TSDuck's version notice.

**Operation**: Update (manual; window Dec-26 07:55 UTC → Dec-28 17:17 UTC). No nightly-job commit has reached `main` since Dec-23.
**Sources**:
- Slack: **checked**, Dec-26 07:55 UTC → Dec-28 17:20 UTC. `#moq`, `#moq-rs`, `#moq-js`, `#libquicr`, `#moq-interop-runner` and `#moq-auth-design-team` were empty. Workspace-wide `is:thread after:2026-12-25`: one `#quic-network-sim` message (not MoQ).
- IETF Datatracker (`tools/ietf_activity.py`): 63 `new_revision` events, none for MoQ documents; no meeting materials.
- Mailing list: one message, the weekly GitHub digest of Dec-27 (nothing the wiki lacked).
- GitHub `moq-wg` (`tools/gh_activity.py --comments`): moq-transport comment on [#2087](https://github.com/moq-wg/moq-transport/issues/2087) and review on [#2096](https://github.com/moq-wg/moq-transport/pull/2096), no merges. msf, loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations: no activity.
- GitHub implementations: moq-dev 377 merges, no release (most titles listed, about 20 descriptions read at least in part). moqlivemock merged [#188](https://github.com/Eyevinn/moqlivemock/pull/188), [#189](https://github.com/Eyevinn/moqlivemock/pull/189), [#190](https://github.com/Eyevinn/moqlivemock/pull/190), [#191](https://github.com/Eyevinn/moqlivemock/pull/191) and [#192](https://github.com/Eyevinn/moqlivemock/pull/192), no release. moqtail merged [#528](https://github.com/moqtail/moqtail/pull/528) and [#529](https://github.com/moqtail/moqtail/pull/529); release PR [#530](https://github.com/moqtail/moqtail/pull/530) open. warp-player: Dependabot PRs only. moq-rs, moq-js, quiche_moq, moqtransport, locmaf, locmaf-id and google/quiche (`quiche/quic/moqt`): no activity.
- Interop runner (`tools/interop.py`): new runs Dec-27 and Dec-28, each diffed against the previous one; all 44 moq-net-media-ts logs of Dec-26, Dec-27 and Dec-28 searched for TSDuck's notice. Runner PRs: none merged, eleven open; [#235](https://github.com/englishm/moq-interop-runner/pull/235) has green CI and no review.
- MoQ Monthly: archive lists #0–#2, no new issue.
- Wiki repo issues and PRs: none open.

**Pages updated**:
- [[moq-lite]]: the -08 redesign. [[moq-dev]]: 0.23 opens, Rattle crates, MPEG-DASH export removed.
- [[moqlivemock]]: unreleased changes on `main`; moqtransport's latest release corrected from v0.15.2 to v0.17.1. [[moqtail]]: `throughputAbr()` and relay logging.
- [[moq-transport]]: #2087 and #2096. [[interop-runner]]: Dec-28 Latest; Dec-26 and Dec-27 into Prior; TSDuck text corrected.
- [[discussions-2026-12]]: *Activity (Dec 26–28)*. [[index]]: digest summary. [[log]]: this entry.

**Key findings**:
- *A version notice hides 2.6 points of interop.* In 22 cells on Dec-28 the only failing check is TSDuck's update notice counted as a continuity error (runner [#232](https://github.com/englishm/moq-interop-runner/issues/232)); without it the run would read 449 of 851 (52.8%). The Dec-26 text on [[interop-runner]] said the notice was gone, from one log; 20 cells failed on it that night too.
- *moq-lite is about to change shape again.* Three weeks after -07 was posted, the -08 text drops its multi-Range subscriptions and moves routing to the kixel draft; moq-lite-07 stays for compatibility.
- *moqlivemock no longer has the FETCH bug on `main`*: the moqtransport upgrade suggested on Dec-26 merged that evening ([#188](https://github.com/Eyevinn/moqlivemock/pull/188)), but v0.20.1 is still the latest release.

# 2026-12-26 — moqtransport gets GOAWAY; moq-dev drops E2EE

**TL;DR**:
- Quiet holiday window for the WG: one review on Setup Options in 0-RTT (#2045); no list, Slack or draft activity.
- **Implementations**: moqtransport v0.17.0/v0.17.1 (GOAWAY, FETCH fix); moq-dev 499 merges, 0.22.8–0.22.11, E2EE deleted.
- **Interop**: Dec-26 = 427/352/52 of 851 (50.2%), −0.8 pt vs Dec-25; moq-go's new retention test costs nine cells.

**Operation**: Update (manual; window Dec-23 22:54 UTC → Dec-26 07:55 UTC). No nightly-job commit has reached `main` since the last entry.
**Sources**:
- Slack: **checked**, Dec-23 23:00 UTC → Dec-26 07:55 UTC. `#moq`, `#moq-rs`, `#moq-js`, `#libquicr`, `#moq-interop-runner` and `#moq-auth-design-team` were empty. Workspace-wide `is:thread after:2026-12-22`: one `#qlog` message (not MoQ).
- IETF Datatracker (`tools/ietf_activity.py`): 115 `new_revision` events, none for MoQ documents; no meeting materials.
- Mailing list: no messages dated Dec-23 or later.
- GitHub `moq-wg` (`tools/gh_activity.py --comments`): moq-transport review on [#2045](https://github.com/moq-wg/moq-transport/pull/2045) and a comment on [#2098](https://github.com/moq-wg/moq-transport/issues/2098), no merges. msf, loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations: no activity.
- GitHub implementations: moq-dev 499 merges, releases moq-relay v0.22.5/v0.22.6 and libmoq, moq-cli, moq-gst, moq-ffi v0.22.8 to v0.22.11 (merge titles listed, descriptions read for about ten). Eyevinn/moqtransport merged [#36](https://github.com/Eyevinn/moqtransport/pull/36), [#37](https://github.com/Eyevinn/moqtransport/pull/37), [#38](https://github.com/Eyevinn/moqtransport/pull/38) (+2,018/−110) and released v0.17.0 and v0.17.1. moq-rs: new [#323](https://github.com/cloudflare/moq-rs/pull/323) and [#324](https://github.com/cloudflare/moq-rs/pull/324), #322 closed. moqtail: comments on #528 and #529, no merges. moq-js, quiche_moq, moqlivemock, warp-player, locmaf, locmaf-id and google/quiche (`quiche/quic/moqt`): no activity.
- Interop runner (`tools/interop.py`): new runs Dec-24, Dec-25 and Dec-26, each diffed against the previous one; logs of the nine moq-go cells and one moq-net-media-ts cell read. Runner PRs: none merged; [#235](https://github.com/englishm/moq-interop-runner/pull/235) opened, [#236](https://github.com/englishm/moq-interop-runner/pull/236) (moq-mbt notes) opened and closed unmerged; eleven open.
- MoQ Monthly: archive lists #0–#2, no new issue.
- Wiki repo issues and PRs: none open.

**Pages updated**:
- [[moqtransport]]: v0.17.0 and v0.17.1. [[moqlivemock]]: runner #235; latest releases corrected to v0.20.1 and, for warp-player, v0.18.1.
- [[moq-dev]]: 0.22.8–0.22.11, kixel links, E2EE removal. [[moq-e2ee]]: implementation status. [[moq-lite]]: Min Age no longer used by moq-dev.
- [[moq-transport]]: #2045 review. [[interop-runner]]: Dec-26 Latest; Dec-23 to Dec-25 into Prior.
- [[discussions-2026-12]]: *Activity (Dec 23–26)*. [[index]]: digest summary. [[log]]: this entry.

**Key findings**:
- *The interop dip is a test-list change.* moq-go's client went from eight cases to ten, and in all nine cells that turned red the only failure is `publish-namespace-multi-publisher-retention`. The drafts allow a relay to refuse the second publisher, which is what runner #229 wants clients to report as a skip.
- *moqlivemock still builds on moqtransport v0.16.0*, which has the FETCH bug fixed in v0.17.1; `mlmrel` relays FETCH, so it is a candidate for the upgrade the release notes recommend.
- *moq-dev keeps pruning.* E2EE went from a finished -01 profile (Dec-02) and a datatracker draft (Dec-08) to deletion on Dec-24, for lack of a product that needs it.

# 2026-12-23 — INVALID_RANGE merged; IANA registry cleanup begins

**TL;DR**:
- moq-transport merges INVALID_RANGE (#2092), #2093 and #2095 (datagram timeouts); #2003 closed for an extension.
- IANA cleanup (#2096); WebTransport drain as an implied GOAWAY (#2097); secure-objects' Key ID collides with 0x2.
- **Implementations**: moq-dev 379 merges, 0.22.6/0.22.7, kixel-00-wip link (#13247); moqtail #529 open; others quiet.
- **Interop**: Dec-23 = 433/347/52 of 851 (50.9%), +0.5 pt vs Dec-22; moq-dev clients move to 0.22 (#231).

**Operation**: Update (manual; window Dec-21 18:45 UTC → Dec-23 23:00 UTC) and maintenance: [[moqtail]]'s Recent Highlights cut from 21 bullets to 8, with stale facts corrected. mbp1 still times out on SSH, so the nightly job has not run since Dec-16.
**Sources**:
- Slack: **checked**, Dec-21 18:45 UTC → Dec-23 23:00 UTC. `#moq-auth-design-team`: Sharma asks whether the AUTH_EXCHANGE sketch is ready for the main repo (Dec-21 20:13 UTC). `#moq`, `#moq-rs`, `#moq-js`, `#libquicr` and `#moq-interop-runner` were empty. Workspace-wide `is:thread after:2026-12-20`: `#qlog` only (not MoQ).
- IETF Datatracker (`tools/ietf_activity.py`): 167 `new_revision` events, none for MoQ documents; no meeting materials.
- Mailing list: no messages dated Dec-21 or later.
- GitHub `moq-wg` (`tools/gh_activity.py --comments`, to Dec-23 22:54 UTC): moq-transport merged [#2092](https://github.com/moq-wg/moq-transport/pull/2092), [#2093](https://github.com/moq-wg/moq-transport/pull/2093) and [#2095](https://github.com/moq-wg/moq-transport/pull/2095) (Dec-22); closed #2003, #2084, #1936 and #2094; new [#2096](https://github.com/moq-wg/moq-transport/pull/2096), [#2097](https://github.com/moq-wg/moq-transport/pull/2097), [#2098](https://github.com/moq-wg/moq-transport/issues/2098) and [#2099](https://github.com/moq-wg/moq-transport/pull/2099); comments on #2087, #1875, #1971, #1814, #881, #2050 and #2065. secure-objects: new [#95](https://github.com/moq-wg/secure-objects/issues/95), comment on #90. msf, loc, privacy-pass, cmsf, catalog-format, moq-operations: no activity. Also read: [englishm/moq-transport#12](https://github.com/englishm/moq-transport/pull/12) (approved by Gupta Dec-21).
- GitHub implementations: moq-dev 379 GitHub merges and one commit without a merge; releases libmoq, moq-cli, moq-gst and moq-ffi v0.22.6 and v0.22.7 (Dec-22). moqtail: new [#529](https://github.com/moqtail/moqtail/pull/529), no merges. moq-rs, moq-js, quiche_moq, moqlivemock, warp-player, moqtransport, locmaf, locmaf-id and google/quiche (`quiche/quic/moqt`): no activity. For the moqtail trim: its release and tag lists, the states of #374, #386, #452, #496, #507, #524, #147 and issue #309, and moqtail's runner registration and its history.
- Interop runner (`tools/interop.py`): new runs Dec-22 and Dec-23; diff Dec-22 → Dec-23; moq-net-media-ts and moq-dev-js → moqlivemock cells counted from the Dec-21 and Dec-23 summaries. Runner PRs: [#231](https://github.com/englishm/moq-interop-runner/pull/231) merged Dec-22; ten open, new [#234](https://github.com/englishm/moq-interop-runner/pull/234); new issues [#232](https://github.com/englishm/moq-interop-runner/issues/232) and [#233](https://github.com/englishm/moq-interop-runner/issues/233).
- MoQ Monthly: still #2 (archive lists #0–#2).
- Wiki repo issues and PRs: none open.

**Pages updated**:
- [[moqtail]]: Recent Highlights from 21 bullets to 8 thematic ones; new *Releases* section; draft-18 and draft-20/22 wire moved into *Draft support*; contributors into the metadata block; corrections below.
- [[moq-transport]]: #2087 and #1875 replies; #2003 closed; new *Smaller items (Dec-22/23)* and *IANA cleanup (Dec-22)*.
- [[moq-secure-objects]]: Key ID property type collision (#95). [[moq-redundant-publishers]]: #2003 closed in its favour. [[moq-c4m]]: AUTH_EXCHANGE sketch approved, main-repo question.
- [[moq-dev]]: 0.22.6/0.22.7; kixel-00-wip link. [[moqlivemock]]: runner issue #233. [[interop-runner]]: Dec-23 Latest; Dec-21 and Dec-22 into Prior.
- [[discussions-2026-12]]: *Activity (Dec 21–23)*. [[index]]: moqtail line, digest summary.
- Corrections in [[discussions-2026-11]] and [[log-2026-11]]: moqtail's relay@0.16.0 (Oct-30) was not the first release since July; relay@0.15.0 was tagged Oct-4.
- [[log]]: this entry.

**Key findings**:
- *The moqtail page had drifted.* Checking it against GitHub for the trim turned up six stale facts: relay@0.15.0 was tagged on Oct-4, though the page and the Nov-1 log called relay@0.16.0 the first release since July; SWITCH_FROM (#386) merged on Oct-6 but was listed as open; the runner has registered moqtail as draft-22 only since Nov-14 (runner #191), not beside a draft-18 endpoint; `relay.moqtail.dev` is draft-22, not draft-14; `<moqtail-canvas>` (#524) was listed as open after it shipped; issue #147 is closed.
- *MOQT is being readied for IANA.* #2096 and the 0x00 question on #881 turn IANA's draft-23 review into registry work, and #2096 already exposed a real collision between secure-objects and MOQT.
- *Frindell questions additions to core transport.* On #2087 he asks what a publisher-lost signal would change for subscribers, two days after proposing PUBLISHER_LOST on Slack, and on #2098 he suggests moving the SETUP alias cache into an extension.

# 2026-12-21 — One fill fetch at a time; LOCMAF design-team list

**TL;DR**:
- #2069 merged: one open fill fetch per subscription, coalescing allowed. Frindell proposes a PUBLISHER_LOST code.
- LOCMAF design team gets its list (17 members, ~12 from MPEG); ad-creative signalling -02 gets a receiver and a review.
- **Implementations**: moq-dev 257 merges + 154 queue commits, 0.22.5; moqtail relay@0.20.0; quiche_moq restructured.
- **Interop**: Dec-21 = 419/339/51 of 831 (50.4%), +1.3 pt vs Dec-16; moqt-nr back since Dec-18.

**Operation**: Update (manual; window Dec-16 21:15 UTC → Dec-21 18:45 UTC). The nightly job did not run on Dec-17–21; mbp1 still times out on SSH.
**Sources**:
- Slack: **checked**, Dec-16 21:15 UTC → Dec-21 18:45 UTC. `#moq`: Frindell's PUBLISHER_LOST proposal and Einarsson's LOCMAF design-team update (both Dec-21); Simon joined. The other five channels were empty. Workspace-wide `is:thread after:2026-12-15`: `#qlog` and `#quic-network-sim` only (not MoQ).
- IETF Datatracker (`tools/ietf_activity.py`): 219 `new_revision` events, none for MoQ documents; no meeting materials. The Feb 8–11 London interim is not on the Datatracker yet; Jan-11 and Jan-25 are.
- Mailing list: Bishop forwarding the moq-locmaf-dt list announcement (Dec-17); Ramadan's review of ad-creative-signaling-02 and Riedl's reply (Dec-19); the weekly GitHub digest (Dec-20). Also read: the [moq-locmaf-dt archive](https://mailarchive.ietf.org/arch/browse/moq-locmaf-dt/), three messages (Dec-14 and Dec-17).
- GitHub `moq-wg` (`tools/gh_activity.py --comments`): moq-transport merged [#2069](https://github.com/moq-wg/moq-transport/pull/2069) (Dec-19 15:52 UTC); new [#2094](https://github.com/moq-wg/moq-transport/issues/2094); closed #2048 and #2066; reviews on #2092, #2093, #1971, #2045, #2065, #2090; comments on #2050 and #2087. msf: new [#242](https://github.com/moq-wg/msf/issues/242), comment on #240. cmsf: #27 updated. loc, secure-objects, privacy-pass, catalog-format, moq-operations: no activity.
- GitHub implementations: moq-dev 259 GitHub merges (257 to `main`, 2 to `release`) and 154 merge-queue commits, net diff over the window at least +11,555/−5,192 (300-file cap); releases libmoq, moq-cli, moq-gst, moq-ffi v0.22.5 and moq-relay v0.22.4 (Dec-20). The first query hit a GitHub 502 and was re-run. moqtail: 5 merges (+1,788/−610), relay@0.20.0 train (Dec-18). quiche_moq: 23 commits (Birne), net +5,269/−4,503. warp-player: #238 (README links). moqtransport: #36 opened. locmaf-id: #13 opened. moq-rs, moq-js, moqlivemock, locmaf, google/quiche moqt: no activity.
- Interop runner (`tools/interop.py`): five new runs, Dec-17 to Dec-21; diffs Dec-16→21 and night by night. Eight Dec-21 moq-net-media-ts logs read: all fail only on TSDuck's version notice. Runner PRs (re-derived): none merged since #228; nine open.
- MoQ Monthly: still #2 (archive lists #0–#2).
- Wiki repo issues and PRs: none open.

**Pages updated**:
- [[moq-transport]]: Fill-Fetch and FILL_PARAMETERS bullets updated; #2087 bullet gains Rathee's reply and PUBLISHER_LOST; new *Fill fetch: one at a time* and *Smaller items (Dec-17–21)*.
- [[joining-fetch]]: "Multiple concurrent fills" becomes "One fill at a time".
- [[quiche-moq]]: Joining FETCH removal in Draft Support (missed on Dec-16, when this log said quiche had no page); birneee/quiche_moq restructuring in Disambiguation.
- [[moq-locmaf]]: design-team list, MPEG presentation, Jan-11 plan. [[moq-cmsf]]: moqtail release; #27 updated for -02.
- [[moqtail]]: relay@0.20.0 highlight; Overview. [[switch-abr]]: moqtail's Backpressure SSTS controller. [[moq-dev]]: 0.22.5 patch.
- [[interop-runner]]: Dec-21 Latest; Dec-16 to Dec-20 folded into Prior. [[discussions-2026-12]]: *Activity (Dec 17–21)*. [[index]]: LOCMAF row, quiche line, digest summary.
- `tools/gh_activity.py`: commits that a merged PR brought in through a merge commit are no longer listed as landed without a merge (#2069's eleven branch commits were); GitHub 502/503/504 answers are retried.
- [[log]]: this entry.

**Key findings**:
- *Fill fetch is settling on single-stream semantics.* One open fill per subscription, parameters copied at start, coalescing allowed: Jennings' by-value question and Frindell's scrubbing case both land in #2069. #2033 and #2076 remain.
- *Unplanned disconnection is turning into a concrete proposal.* #2087 and Frindell's PUBLISHER_LOST would let a relay tell subscribers that a track is interrupted rather than ended.
- *The LOCMAF design team is mostly MPEG people.* About 12 of 17 list members come from MPEG, which fits the liaison's request for joint work.
- *Interop is up only because moqt-nr came back.* The TSDuck notice has cost moq-net-media-ts its cells for six nights; fixing the check would add about two points.

# 2026-12-16 (evening) — moqtail follows CMSF -02; quiche drops Joining FETCH

**TL;DR**:
- moqtail's player adopts CMSF -02 within 10 h; Law proposes rebuilding SSTS on SWITCH_FROM (moqt-ssts#13, open).
- **Implementations**: moq-dev 18 queue commits (+8.4k/−2.9k); moqtail CMSF -02; quiche removes Joining FETCH (−976).
- **Interop**: no new run; Dec-16 stands at 408/353/51 of 831 (49.1%).

**Operation**: Update (manual; window Dec-16 13:38 → 21:15 UTC), after the user's note that CMSF -02 is out. -02 was covered in the entry below; this run adds its raw text and the first implementation.
**Sources**:
- Slack: **checked**, Dec-16 13:38 → 21:15 UTC. All six channels empty. Workspace-wide `is:thread after:2026-12-15`: one `#quic-network-sim` message (not MoQ).
- IETF Datatracker (`tools/ietf_activity.py`): 31 `new_revision` events, none for MoQ documents; no meeting materials.
- Mailing list: one message dated Dec-16, the CMSF -02 announcement already logged below.
- GitHub `moq-wg` (`tools/gh_activity.py --comments`): no merges. moq-transport: Law commented on [#2070](https://github.com/moq-wg/moq-transport/pull/2070); Sharma force-pushed three commits to [#2065](https://github.com/moq-wg/moq-transport/pull/2065). msf, loc, secure-objects, privacy-pass, cmsf, catalog-format: no activity. moq-operations: the first run printed an ERROR, because GitHub answers HTTP 409 for the commits of an empty repository; after the fix it reports no activity.
- GitHub implementations: moq-dev 18 commits through its merge queue (kixelated), net +8,448/−2,850 in 258 files, no GitHub merges, no release. moqtail 1 commit ([52a29bba](https://github.com/moqtail/moqtail/commit/52a29bba), CMSF -02). google/quiche moqt: [6a8326cb](https://github.com/google/quiche/commit/6a8326cbdce14a7fb0a72390c54090ceaf9578b0) (Duke, Joining FETCH removed). moq-rs, moq-js, quiche_moq, moqlivemock, warp-player, moqtransport, locmaf, locmaf-id: no activity. Also read: [wilaw/moqt-ssts#13](https://github.com/wilaw/moqt-ssts/pull/13), linked from #2070.
- Interop runner (`tools/interop.py runs`): no new run; newest is 2026-12-16_001629. Runner PRs: none merged since #228; nine open.
- MoQ Monthly: still #2 (archive lists #0–#2).
- Wiki repo issues and PRs: none open.

**Pages updated**:
- `sources/ietf-drafts/`: added `draft-ietf-moq-cmsf-02.txt` and `draft-sharma-moq-trace-context-01.txt`.
- [[moq-cmsf]]: raw-text pointer; moqtail added to Implementations. [[moqtail]]: Overview notes CMSF -02.
- [[joining-fetch]]: new Implementations section (quiche removal and its stopgap). [[switch-abr]]: SSTS on `SWITCH_FROM`.
- [[discussions-2026-12]]: new section *Activity (Dec 16, evening)*. [[index]]: CMSF row, switch-abr line, digest summary.
- `tools/gh_activity.py`: an empty repository reports no activity instead of an ERROR.
- [[log]]: this entry.

**Key findings**:
- *CMSF -02 is enforced, not just read.* moqtail rejects `cmaf` tracks without `initRef`, `bitrate` and the other §3.7.2 fields, even in a `draft-01` catalog. A publisher that omits them stops playing in moqtail's player.
- *quiche catches up with draft-20.* It removed Joining FETCH, but has no `FILL_PARAMETERS` yet; the stopgap is a subscription plus a full-range Standalone FETCH.
- *`SWITCH_FROM` gains a second user.* If SSTS #13 lands, the semantics settled in #2070 also define server-side switching.

# 2026-12-16 — CMSF -02; shared Track Aliases folded into #1875

**TL;DR**:
- CMSF -02 published: aligned with MSF -02, MoQT -23 and LOC -05; adds stream mapping, SAP timeline and emsg field.
- Frindell folds shared Track Alias (#2091) into #1875; #2085 and #2064 merge; trace-context -01 adds Object tracing.
- **Implementations**: moq-dev 29 merges + 146 merge-queue commits, no release; quiche_moq merges #3–#7.
- **Interop**: Dec-16 = 408/353/51 of 831 (49.1%), −2.3 pt; 20 cells lost to a TSDuck version notice, not interop.

**Operation**: Update (manual; window Dec-15 10:52 UTC → Dec-16 13:38 UTC). The nightly job did not run: no commit after 50d5dd4, and mbp1 timed out on SSH at 13:37 UTC.
**Sources**:
- Slack: **checked**, Dec-15 10:52 UTC → Dec-16 13:38 UTC. All six channels empty. Workspace-wide `is:thread after:2026-12-14`: the end of the rind thread in `#general` (Curley, Burdess); `#quic-network-sim` (not MoQ).
- IETF Datatracker (`tools/ietf_activity.py`): 70 `new_revision` events; for MoQ, [draft-ietf-moq-cmsf-02](https://datatracker.ietf.org/doc/draft-ietf-moq-cmsf/02/) (Dec-16 09:53 UTC) and [draft-sharma-moq-trace-context-01](https://datatracker.ietf.org/doc/draft-sharma-moq-trace-context/01/) (Dec-16 00:28 UTC). No meeting materials; no interim-32 minutes yet. Both drafts read in full (CMSF -02 change log and §3.7.5; trace-context -00 and -01 compared).
- Mailing list: one message, the I-D announcement for CMSF -02 (Dec-16).
- GitHub `moq-wg` (`tools/gh_activity.py --comments`): moq-transport merged [#2085](https://github.com/moq-wg/moq-transport/pull/2085) (Dec-15 17:04 UTC) and [#2064](https://github.com/moq-wg/moq-transport/pull/2064) (20:08 UTC); new [#2092](https://github.com/moq-wg/moq-transport/pull/2092) and [#2093](https://github.com/moq-wg/moq-transport/pull/2093); closed #2091 (duplicate of #1875), #2063, #2059, #1588 and #1308. Comments on [#1875](https://github.com/moq-wg/moq-transport/issues/1875) (Frindell, yangfurong) and #2069 (Frindell); approvals on #1971, #2065, #2050 (Frindell) and #2093 (Suhas). cmsf merged [#34](https://github.com/moq-wg/cmsf/pull/34), [#33](https://github.com/moq-wg/cmsf/pull/33) and [#35](https://github.com/moq-wg/cmsf/pull/35) (Dec-16 07:52–09:40 UTC), closing #32 and #16. msf, loc, secure-objects, privacy-pass, catalog-format, moq-operations: no activity.
- GitHub implementations: moq-dev 29 GitHub merges (+12,422/−6,070) and 146 commits landed through its merge queue (net diff over the window at least +7,921/−3,942; the compare API stops at 300 files); no release. quiche_moq merged [#3](https://github.com/birneee/quiche_moq/pull/3)–[#7](https://github.com/birneee/quiche_moq/pull/7) (Cech) plus 12 direct commits, 9 by Birne. moq-rs, moq-js, moqtail, google/quiche moqt, moqlivemock, warp-player, moqtransport, locmaf, locmaf-id: no activity.
- Interop runner (`tools/interop.py diff`): [Dec-16](https://englishm.github.io/moq-interop-runner/results/2026-12-16_001629/report.html) 408/353/51/19 (49.1%) vs Dec-15 427/335/51/18 (51.4%); 28 cells changed, 23 of them from pass, 20 of those moq-net-media-ts. All 20 failing logs read: each fails only `continuity`, on TSDuck's "new TSDuck version 3.46-5001 is available" line. Runner PRs (re-derived): last merge #228 (Dec-08); nine open, newest #229.
- MoQ Monthly: still #2.
- Wiki repo issues and PRs: none open (`gh issue list` and `gh pr list`, through `gh_activity.py`).

**Pages updated**:
- [[moq-cmsf]]: -02 header, History, Recent Highlights (the #33 bullet becomes the -02 bullet; emsg bullet rewritten from the spec text).
- [[moq-transport]]: Track Alias bullet (#2091 → #1875, afrind#25, yangfurong's proposal); Smaller items (Dec-14) updated for #2085; new Smaller items (Dec-15/16).
- [[interop-runner]]: Dec-16 Latest with the TSDuck explanation; Dec-15 folded into Prior.
- [[quiche-moq]]: all seven Cech PRs merged. [[moq-dev]]: Overview notes the merge queue.
- [[discussions-2026-12]]: new section *Activity (Dec 15–16)*. [[index]]: CMSF row, trace-context -01, digest summary.
- `tools/gh_activity.py`: also lists commits that reached the default branch without a GitHub merge, with the net diff over the window, and tags PRs that landed that way.
- [[log]]: this entry.

**Key findings**:
- *CMSF -02 draws its own boundary.* It doubles to 38 pages and starts with a list of where it departs from MSF. Requiring `initRef` and banning Object-property headers settles one CMAF header per track, and the SAP-type timeline gives players a join map without parsing media.
- *Track Alias identity is converging on one thread.* #1875, #2091 and the reset-stream case now sit together, with a concrete proposal to put the Request ID in data-plane headers. If the Request ID becomes mandatory, that is a data-plane wire change for draft-24.
- *The interop headline moved for a reason outside MoQ.* A TSDuck release made one client's continuity parser fail 20 cells; the pass rate fell 2.3 pt with no protocol or implementation change.
- *PR counts now undercount moq-dev.* With the merge queue, GitHub showed 29 merges while 175 changes landed. The helper now counts commits on `main` as well.

# 2026-12-15 (maintenance) — Monthly log archives, helper scripts, tracked nightly job

**TL;DR**:
- The log is split by month (log.md keeps December); three checked-in helpers replace each run's one-off scripts.
- The nightly job's script and prompt are now tracked; the prompt defers to CLAUDE.md and the script pushes.
- **Implementations**: not re-checked (the Dec-15 entry covers them).
- **Interop**: no new run since Dec-15.

**Operation**: Update (manual; wiki maintenance, no source window)
**Sources**:
- None checked for news. The helpers were tested on the Dec-15 window (Dec-14 12:00 UTC onwards) and reproduce that entry's findings: interop 427/335/51/18 of 831 (51.4%, +0.4 pt, 4 cells to pass, 1 from pass, three remote relays with no pass); eight interim-31/32 meeting materials and no draft revision on the Datatracker; one list message (interim-31 minutes); moq-transport #2090/#2091; quiche_moq and moqtail merges; this wiki's PR #5 and issue #4.

**Pages updated**:
- [[log]]: entries before December moved, byte for byte and in order, to [[log-2026-11]], [[log-2026-10]], [[log-2026-09]], [[log-2026-08]], [[log-2026-07]], [[log-2026-06]], [[log-2026-05]] and [[log-2026-04]] (248 entries in all; log.md went from 2.4 MB to 59 KB). An *Earlier months* line under the intro links them.
- `tools/rotate_log.py` (new): moves earlier months out of log.md after each entry and rebuilds the *Earlier months* line; a second run changes nothing.
- `tools/gh_activity.py` (new): GitHub activity in a window for every tracked repository, the runner's last 20 merged PRs by merge time, and this wiki's open issues **and** PRs; `--comments` adds comments and reviews.
- `tools/ietf_activity.py` (new): Datatracker revisions of MoQ documents and the mailing list's messages in a window; `msg` prints one message.
- `tools/interop.py` (new): headline numbers, changed cells and remote-relay pass counts for two nightly runs.
- `scripts/update-wiki.sh`, `scripts/update-prompt.md`, `scripts/README.md`: now tracked (only the logs stay ignored). The wrapper checks the token and `gh`, takes a lock, rebases onto `origin/main`, runs Claude Code, then rebases and pushes without force; tested in a scratch repository for a normal run, a push race, a dirty tree, a missing token and a held lock. The prompt points to the CLAUDE.md workflow and adds only the unattended-run rules.
- `CLAUDE.md`: Update Workflow steps name the helpers; new *Helper Scripts* section; log.md holds the current month and `rotate_log.py` runs after each entry.

**Key findings**:
- *The old nightly prompt had drifted far from CLAUDE.md.* The April copy read only #moq, six WG repos and five implementation repos, had no interop-runner step, and told the job not to push. Unpushed nightly commits make the next sync's fast-forward fail, which stops the job until someone fixes it by hand.
- *The live copy on mbp1 is still the old one.* mbp1 did not answer on SSH. When it is back, its untracked copies must be swapped for the tracked files once; `scripts/README.md` gives the steps.
- *python.org Python on this laptop has no CA certificates,* so the helpers fetch over HTTPS with `curl` rather than `urllib`.

# 2026-12-15 (supplemental) — Contributor PR merged; wiki-repo checks added

**TL;DR**:
- Marzot's PR #5 merged (squash 0e65096) and closed issue #4; it also fixes the stale OpenMOQ row in the overview.
- CLAUDE.md: every run lists the wiki's open issues and PRs and re-checks each Sources line; Dec-14 line fixed.
- **Implementations**: not re-checked (the Dec-15 entry covers them).
- **Interop**: no new run since Dec-15.

**Operation**: Update (manual; wiki maintenance, no source window)
**Sources**:
- tobbee/moq-llm-wiki: PR [#5](https://github.com/tobbee/moq-llm-wiki/pull/5) (gmarzot, opened Dec-14 18:32 UTC, "Fixes #4") and issue [#4](https://github.com/tobbee/moq-llm-wiki/issues/4). The Claude Code transcripts of the Dec-1 to Dec-15 manual runs.
- Not checked in this entry: Slack, GitHub `moq-wg` and implementations, mailing list, Datatracker, interop runner and MoQ Monthly. The Dec-15 entry checked them up to 10:52 UTC.

**Pages updated** (the first three through PR #5):
- [[openmoq]]: licence (Apache-2.0), container image `ghcr.io/openmoq/moqx`, transports, and a separate openmoq/moxygen entry. The PR's other OpenMOQ changes were already on `main` from the Dec-15 entry, so the conflict was resolved by keeping main's moqx section.
- [[overview]]: the OpenMOQ row lists drafts 16 · 18 · 22 for moqx and links the repository. It still said "16 · 18 (moqx; d14 dropped Sep-28)".
- [[relays]]: new Implementations section listing the 13 relays the overview tracks.
- [[log]]: this entry. The Dec-14 Sources line on MoQ Monthly and wiki issues now says they were not checked.
- `CLAUDE.md`: Update Workflow step 6 (MoQ Monthly), step 7 (this wiki's open issues **and** PRs) and a rule that every Sources line comes from a check made in the same run. moq-operations, Eyevinn/locmaf and Eyevinn/locmaf-id added to the repository lists, which runs already checked.

**Key findings**:
- *Why issue #4 was missed on Dec-14.* That run listed GitHub issues only for the `moq-wg`, implementation and runner repositories. Its Sources still ended with "Wiki repo issues: none open", copied from earlier entries; its session also held the Dec-10 run's empty issue list. The other manual runs from Dec-1 to Dec-12 all listed the wiki's issues. The step was never in the CLAUDE.md workflow.
- *Why PR #5 was missed on Dec-15.* That run used `gh issue list`, which leaves out pull requests. It then corrected the same OpenMOQ facts on `main`, which put the PR in conflict.
- *Landing a contributor PR without a force push.* `main` was merged into the PR branch (the contributor allows maintainer edits), the conflict resolved there, and the PR squash-merged. `main` stays linear and the contributor keeps the credit.
- *The nightly job is still down.* mbp1 did not answer on SSH on Dec-15, as on Dec-09; the last log entry from the nightly job is Nov-22. Its prompt lives only on mbp1 (`scripts/` is gitignored), so the new steps don't reach it until the prompt there is updated.

# 2026-12-15 — Interim-32: SWITCH_FROM, Subgroup Properties, FilterSets

**TL;DR**:
- Interim-32 narrows SWITCH_FROM to Group alignment with a wall-clock timeout; a Subgroup Properties poll reads 8–4–2.
- Swett's #2090 folds five Range Filter parameters into two so updates replace all filters; interim-31 minutes out.
- **Implementations**: moq-dev 163 merges (+39.7k/−23.2k), no release; quiche_moq merges #1–#2; moqtail #511.
- **Interop**: Dec-15 = 427/335/51 of 831 (51.4%), +0.4 pt vs Dec-14; 4 cells up, 1 down; 3 remote relays still dark.

**Operation**: Update (manual; window Dec-14 12:00 UTC → Dec-15 10:52 UTC)
**Sources**:
- Slack: **checked**, Dec-14 12:00 UTC → Dec-15 10:52 UTC, all six channels plus a workspace-wide `is:thread after:2026-12-13`. `#moq`: three messages during the interim (English: Meetecho froze at the show of hands; Law: 10-second dropouts). `#moq-interop-runner`: Yusuke Nakamura joined. Others empty. `#general`: Curley on rind (`kixel-ai/rind`, Lean-verified crypto) and on Gregoire's kuic benchmark.
- IETF Datatracker: no new or revised MoQ draft (118 `new_revision` events since Dec-14 11:00 UTC; the MoQ ones are meeting materials). interim-32: slides *LOCMAF way forward*, *Subgroup Properties options*, *MOQT issues and PRs* (Dec-14 15:24–17:32 UTC); bluesheets, chat log, poll and [recording](https://youtu.be/4ZhL_fJNL5E) posted afterwards. No interim-32 minutes yet. interim-31 minutes posted Dec-14 18:23 UTC.
- Mailing list: one new message, Westerlund *"Minutes for 2026-11-30 Interim"* (Dec-14), read in full.
- GitHub `moq-wg`: moq-transport has had no merge since #2088 (Dec-14 06:43 UTC). New: [#2090](https://github.com/moq-wg/moq-transport/pull/2090) (Swett, Dec-14 19:22 UTC, +138/−230, fixes #2075) and issue [#2091](https://github.com/moq-wg/moq-transport/issues/2091) (yangfurong, Dec-15 03:16 UTC). [#2070](https://github.com/moq-wg/moq-transport/pull/2070): changes requested by Jennings (Dec-14 14:13 UTC), comment by Gürel, retitled and rebased onto `main` by Swett (19:00–19:35 UTC), four Swett suggestions (Dec-14 22:18 → Dec-15 01:37 UTC). [#2085](https://github.com/moq-wg/moq-transport/pull/2085): approvals from Suhas, sharmafb and sandarsh. Comments by Frindell on [#1662](https://github.com/moq-wg/moq-transport/issues/1662), [#2003](https://github.com/moq-wg/moq-transport/issues/2003) (close Dec-18; relabelled NotTransport) and [#1681](https://github.com/moq-wg/moq-transport/issues/1681) (BLOCKED removed). #2069 and #1997 were only merged up from `main`. msf, loc, secure-objects, privacy-pass, cmsf, catalog-format and moq-operations: flat.
- GitHub implementations:
  - **moq-dev/moq**: 163 merges (+39,670/−23,248; 160 by kixelated), no release or tag in the window. [#11831](https://github.com/moq-dev/moq/pull/11831) native video delay-target estimation (+2,678/−2,389), [#11903](https://github.com/moq-dev/moq/pull/11903) leaf client-certificate serial reported to auth servers, [#11868](https://github.com/moq-dev/moq/pull/11868) nonzero NodeId throughout the `kixel-net` router (breaking), [#11580](https://github.com/moq-dev/moq/pull/11580) relay dials cluster peers from its listening socket, [#11772](https://github.com/moq-dev/moq/pull/11772) live bitrate caps on WebSocket sessions, [#11749](https://github.com/moq-dev/moq/pull/11749) Kotlin and Swift interop clients, [#11761](https://github.com/moq-dev/moq/pull/11761) SCReAMv2 synced with draft-03.
  - **birneee/quiche_moq**: [#1](https://github.com/birneee/quiche_moq/pull/1) and [#2](https://github.com/birneee/quiche_moq/pull/2) (Cech) merged Dec-14 ~14:00 UTC, plus one Birne commit; #3–#7 still open.
  - **moqtail**: [#511](https://github.com/moqtail/moqtail/pull/511) SSTS backpressure algorithm (fatih-alperen), merged Dec-14 16:14 UTC.
  - **Eyevinn/warp-player**: Dependabot only. moq-rs, moq-js, google/quiche moqt, moqlivemock, moqtransport, locmaf: no activity.
  - **openmoq/moqx** (not a tracked repo): v0.4.0-rc2, Dec-15 01:37 UTC.
- Interop runner: [Dec-15](https://englishm.github.io/moq-interop-runner/results/2026-12-15_001828/report.html) 427/335/51/18 (51.4%), 22×21, target draft-18, at 247 · ahead 555 · behind 29; summary.json diffed per cell against Dec-14. Fail→pass: moq-go → moq-dev-rs (WT), moq-wasm → moq-dev-rs (WT), moq-rs-draft-14 → moq-rs-draft-14 (WT), moq-dev-js → moqx (Docker). Pass→fail: stitcher-moq-media → moq-rs-draft-18 (Docker). Relay passes: moq-dev-rs 36, moqx 28, quiche-moq 8 (Docker only), red5-moq-relay 0, moqt-nr 0. Runner merges (re-derived with `gh pr list`): none since #228 (Dec-08); no new PR since #229 (Dec-09).
- MoQ Monthly: still #2.
- Wiki repo issues: [#4](https://github.com/tobbee/moq-llm-wiki/issues/4) (gmarzot, opened Dec-12 22:14 UTC, follow-up Dec-14 18:19 UTC): moqx repository, releases and draft defaults on the OpenMOQ page were out of date. The Dec-14 entry said no issues were open and missed it. Each claim was checked against openmoq/moqx (releases, `docs/config.md`, `docker/entrypoint.sh`, `docker/Dockerfile`) and the runner's `implementations.json`, then fixed. The issue is still open.

**Pages updated**:
- [[interim-meetings]]: interim-32 marked held, with outcomes from slides, chat and poll; interim-31 row gains the minutes link and what they add.
- [[moq-transport]]: SWITCH_FROM bullet (Jennings's review, interim direction, retitle); Range Filters bullet (#2075 → #2090); new bullets on Subgroup Properties, Track Alias vs subscription identity (#2091) and smaller Dec-14 items; #1857 points to the new bullet.
- [[moq-locmaf]]: interim-32 bullet.
- [[openmoq]]: moqx section rewritten (own repo, v0.3.9 and v0.4.0 RCs, drafts 16/18/22 and defaults, public relay); Interop and Related lines. [[moxygen]]: fork sentence. [[interop-runner]]: moqx row notes drafts 16/18/22.
- [[quiche-moq]]: Cech's first two PRs merged.
- [[interop-runner]]: Dec-15 Latest; Dec-14 folded into Prior.
- [[discussions-2026-12]]: new section *Activity (Dec 14–15)*. [[index]]: OpenMOQ line and digest summary.
- [[moq-dev]] (separate commit): Recent Highlights trimmed from 22 bullets to 8; release trains moved to a new Releases section.
- [[log]]: this entry.

**Key findings**:
- *SWITCH_FROM is being narrowed to make it shippable.* Group alignment only, a wall-clock switch timeout and spelled-out relay rules; the behind-live down-switch Simon argued for may be left to pause or unsubscribe instead.
- *Filter updates become atomic.* #2090 drops SetIDs for nested FilterSets in two parameters and retires 0x27–0x29. If merged it is the second draft-24 wire change after Object Flags.
- *Subgroup Properties may not happen.* The show of hands leaned 8–4 to "semantics #1", which the deck defines as doing nothing; the minutes will say whether the chairs read it as closing #2023.
- *Track Alias semantics are back.* #2091 shows that shared aliases leave subscription-level accounting undefined for the subscriber, the gap Track Alias reuse (#1856) only warned about.

# 2026-12-14 — LOCMAF design-team plan; quiet weekend

**TL;DR**:
- Einarsson posts how the proposed LOCMAF design team would run (Dec-13): content coding only, open, GitHub-first, mid-2027.
- moq-transport merges editorial #2088 only; Frindell replies on #2089 and #2087, approves #2072, unparks #1971.
- **Implementations**: moq-dev 216 merges (+76.8k/−30.7k), gst/ffi 0.22.4; quiche_moq gets 7 outside PRs; quiche 1 commit.
- **Interop**: Dec-14 = 424/338/51 of 831 (51.0%), flat third night vs Dec-12; quiche-moq, Red5, moqt-nr remote still down.

**Operation**: Update (manual; window Dec-12 07:20 UTC → Dec-14 12:00 UTC)
**Sources**:
- Slack: **checked**, Dec-12 07:20 UTC → Dec-14 12:00 UTC, all six channels plus a workspace-wide `is:thread after:2026-12-11`. MoQ channels: nothing new. `#general`: Paul Gregoire's quicst thread (Dec-13, 15 replies, incl. Curley and Matt Joras on kuic and mvfstr).
- IETF Datatracker: no new or revised MoQ draft (126 `new_revision` events since Dec-12 07:00 UTC, none MoQ). `draft-ietf-moq-uri` not yet posted. interim-32 (today 17:30 UTC): materials unchanged since Dec-10 (agenda rev-01, chair slides). interim-31: still no minutes. draft-cenzano-moq-media-interop: still -03 (expired).
- Mailing list: Einarsson *"LOCMAF design team: how I intend to run it"* (Dec-13 22:06 UTC, read in full); weekly GitHub digest (Dec-13). No replies yet to Westerlund's Dec-11 LOCMAF message.
- GitHub `moq-wg`: moq-transport merged [#2088](https://github.com/moq-wg/moq-transport/pull/2088) (Dec-14 06:43 UTC, editorial). Comments: [#2089](https://github.com/moq-wg/moq-transport/pull/2089) (Suhas Dec-12, Frindell Dec-12/13), [#2087](https://github.com/moq-wg/moq-transport/issues/2087) (Frindell Dec-14), [#1971](https://github.com/moq-wg/moq-transport/pull/1971) (Frindell, *Parked* label removed Dec-14). Reviews: [#2072](https://github.com/moq-wg/moq-transport/pull/2072) approved by Frindell; [#2070](https://github.com/moq-wg/moq-transport/pull/2070) comment by Yu You. msf, loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations: flat.
- GitHub implementations:
  - **moq-dev/moq**: 216 merges (+76,784/−30,708; 196 by kixelated). Releases moq-gst and moq-ffi v0.22.4 (Dec-14 ~04:02 UTC); moq-relay stays v0.22.2. [#11349](https://github.com/moq-dev/moq/pull/11349) TLS configs into `moq_crypto::tls` (+4,974/−4,529), [#11475](https://github.com/moq-dev/moq/pull/11475) backports prioritized send admission and a bounded route outbox to `release`, [#11395](https://github.com/moq-dev/moq/pull/11395) kuic path failover (dawsinb), [#11325](https://github.com/moq-dev/moq/pull/11325) ACK frequency, [#10988](https://github.com/moq-dev/moq/pull/10988) tiered live-group cache, [#11070](https://github.com/moq-dev/moq/pull/11070) per-track egress stats (wrangelvid), [#11468](https://github.com/moq-dev/moq/pull/11468) catalog conformance fixes, [#11512](https://github.com/moq-dev/moq/pull/11512) Opus pre-skip at 48 kHz.
  - **birneee/quiche_moq**: PRs [#1](https://github.com/birneee/quiche_moq/pull/1)–[#7](https://github.com/birneee/quiche_moq/pull/7) opened by Hendrik Cech (TUM), Dec-14, all open (largest #4, +159/−24).
  - **google/quiche moqt**: `a497c89a` adds `MoqtSubgroup`. moq-rs, moq-js, moqtail, moqlivemock, warp-player, moqtransport, locmaf, locmaf-id: no activity.
- Interop runner: [Dec-13](https://englishm.github.io/moq-interop-runner/results/2026-12-13_001927/report.html) 424/338/51/18 (51.0%; 5 fail→pass, 5 pass→fail vs Dec-12) and [Dec-14](https://englishm.github.io/moq-interop-runner/results/2026-12-14_001938/report.html) 424/338/51/18 (51.0%; 8 fail→pass, 7 pass→fail, 1 pass→timeout, 1 timeout→fail), 22×21, target draft-18, at 247 · ahead 555 · behind 29; summary.json diffed per cell. Relay passes Dec-14: moq-dev-rs 34, moqx 27, quiche-moq 8 (Docker only), red5-moq-relay 0, moqt-nr 0. Runner merges (re-derived with `gh pr list`): none since #228 (Dec-08); no PR opened or updated since Dec-11. Open: #229, #212, #175.
- MoQ Monthly and wiki repo issues: not checked in this run. This line first read "MoQ Monthly: still #2. Wiki repo issues: none open.", copied from earlier entries, while issue #4 had been open since Dec-12 22:14 UTC (corrected Dec-15; see the supplemental entry).

**Pages updated**:
- [[moq-locmaf]]: new bullet on Einarsson's design-team plan. [[tobbe-einarsson]]: one sentence on it.
- [[moq-transport]]: #2089 and #2087 bullets (Frindell's replies), SWITCH_FROM bullet (Yu You), new #2072 bullet.
- [[moq-discovery]]: #1971 unparked.
- [[quiche-moq]]: birneee/quiche_moq paragraph records the first outside PRs.
- [[moq-dev]]: gst/ffi 0.22.4 in the 0.22 highlight.
- [[interop-runner]]: Dec-14 Latest; Dec-12/13 folded into the Prior paragraph, older December cuts shortened.
- [[interim-meetings]]: interim-32 row notes the LOCMAF plan and unchanged materials.
- [[discussions-2026-12]]: new section *Activity (Dec 12–14)*. [[index]]: digest summary.
- [[log]]: this entry.

**Key findings**:
- *The LOCMAF design team now has a concrete charter to discuss.* It is narrow (content coding only), leaves the MOQT mapping with the WG and CMAF/ISOBMFF with MPEG, and asks the chairs two practical questions: a separate list, and whether the work can stay in Eyevinn's GitHub.
- *Code-point space is getting attention.* Frindell would size the one-byte application-specific property range for MSF at 8–16 points, a sign the one-byte space is being rationed.
- *Relay-loss semantics may come back.* Frindell is open to a PUBLISHER_LOST error code, which would let relays tell subscribers that a publisher vanished, without the spec mandating teardown.
- *The interop rate is stuck by outages, not regressions.* Three remote relays (quiche-moq, Red5, moqt-nr) contribute no passes, and the rest of the matrix churns evenly night to night.

# 2026-12-12 — LOCMAF design team proposed; draft-21 consensus call

**TL;DR**:
- Chairs propose a WG design team with MPEG experts for LOCMAF's content coding, led by Einarsson (Dec-11).
- Duke closes the draft-20 call and opens -20 → -21 (due Jan-4); Dec-14 agenda: LOCMAF, SWITCH, Subgroup Properties.
- **Implementations**: moq-dev 130 merges (+48.7k/−60.8k), relay v0.22.2, drops Dart and OBS; moqtail #520 Video.js.
- **Interop**: Dec-12 = 424/338/51 of 831 (51.0%), −1.0 pt vs Dec-10; quiche-moq remote endpoint down since Dec-11.

**Operation**: Update (manual; window Dec-10 10:00 UTC → Dec-12 07:20 UTC)
**Sources**:
- Slack: **checked**, Dec-10 10:00 UTC → Dec-12 07:20 UTC, all six channels plus `is:thread after:2026-12-09` (workspace-wide). Nothing new; the last message is afrind's Dec-09 20:31 UTC reply in the GOAWAY thread.
- IETF Datatracker: no new or revised MoQ draft (no `new_revision` event for a MoQ-related draft since Dec-10 09:00 UTC). interim-32: agenda rev-01 and chair slides posted Dec-10 23:19 UTC. interim-31: still no minutes. draft-cenzano-moq-media-interop: still -03 (expired).
- Mailing list: Frindell *"Draft Agenda for 12/14 Interim"* (Dec-10 21:37 UTC); Duke *"Re: Draft-20 diff consensus call"* (closed, Dec-10 23:09 UTC) and *"draft-20 to -21 consensus call"* (Dec-10 23:17 UTC); Westerlund *"Proposed way forward with LOCMAF"* (Dec-11). All four read from the archive.
- GitHub `moq-wg`: moq-transport merged [#2083](https://github.com/moq-wg/moq-transport/pull/2083) (Dec-10 19:18 UTC, closes #1987–#1989); closed #1674. Approvals on [#2064](https://github.com/moq-wg/moq-transport/pull/2064) (Swett, Frindell, Vasiliev), [#2085](https://github.com/moq-wg/moq-transport/pull/2085) (Swett) and [#1853](https://github.com/moq-wg/moq-transport/pull/1853) (Swett). Review threads on [#2069](https://github.com/moq-wg/moq-transport/pull/2069) and #1853. New: [#2089](https://github.com/moq-wg/moq-transport/pull/2089) (Frindell, application-specific vs Private Use ranges), [#2088](https://github.com/moq-wg/moq-transport/pull/2088) (Gupta, heading fix), issue [#2087](https://github.com/moq-wg/moq-transport/issues/2087) (Rathee, unplanned publisher disconnection). cmsf: Law's reply and Simon's two reviews with suggestions on [#33](https://github.com/moq-wg/cmsf/pull/33) (Dec-10). msf, loc, secure-objects, privacy-pass, catalog-format, moq-operations: flat.
- GitHub implementations:
  - **moq-dev/moq**: 130 merges (+48,727/−60,814). Releases moq-relay v0.22.2 and moq-cli, moq-ffi, moq-gst, libmoq v0.22.3 (Dec-11 ~03:40–04:25 UTC). [#11240](https://github.com/moq-dev/moq/pull/11240) kuic extra paths (+9,556/−816); [#11332](https://github.com/moq-dev/moq/pull/11332) deletes Dart/Flutter bindings (−9.8k); [#11347](https://github.com/moq-dev/moq/pull/11347) OBS to moq-dev/obs (−19.6k); [#11334](https://github.com/moq-dev/moq/pull/11334) moq-transcribe to moq.pro; [#10666](https://github.com/moq-dev/moq/pull/10666)/[#10667](https://github.com/moq-dev/moq/pull/10667)/[#10696](https://github.com/moq-dev/moq/pull/10696) relay embedder hooks (Frando); [#11130](https://github.com/moq-dev/moq/pull/11130) direct named-broadcast reads; [#10978](https://github.com/moq-dev/moq/pull/10978) iOS capture.
  - **moqtail**: [#520](https://github.com/moqtail/moqtail/pull/520) merged (`<moqtail-video>` on the Video.js v10 adapter, +372/−232); [#524](https://github.com/moqtail/moqtail/pull/524) opened (`<moqtail-canvas>` for LOC).
  - **Eyevinn**: moqlivemock [#187](https://github.com/Eyevinn/moqlivemock/pull/187) (moqtransport v0.16.0, quic-go v0.66.0, webtransport-go v0.14.0); moqtransport [#35](https://github.com/Eyevinn/moqtransport/pull/35) (`x/net` v0.64.0). No releases.
  - moq-rs, moq-js, google/quiche moqt, birneee, warp-player, locmaf: no activity.
- Interop runner: [Dec-11](https://englishm.github.io/moq-interop-runner/results/2026-12-11_001807/report.html) 413/349/51/18 (49.7%) and [Dec-12](https://englishm.github.io/moq-interop-runner/results/2026-12-12_001736/report.html) 424/338/51/18 (51.0%), 22×21, target draft-18, at 247 · ahead 555 · behind 29. Dec-10 → Dec-11: 22 pass→fail, 3 fail→pass, 3 fail→timeout. Dec-11 → Dec-12: 14 fail→pass, 3 pass→fail. summary.json diffed per cell; one quiche-moq log read (connect timeout to `quichemoq.dev:443`). Runner merges (re-derived with `gh pr list`): none since #228 (Dec-08). Open: #229, #212, #175.
- MoQ Monthly: still #2. Wiki repo issues: none open.

**Pages updated**:
- [[moq-locmaf]]: status line and a new bullet for the chairs' Dec-11 design-team proposal; Dec-16 MPEG meeting time.
- [[moq-transport]]: Fill-Fetch bullet (Dec-10 replies, #2064), SWITCH_FROM bullet (#1674 closed, Dec-14 slot), new bullets on registry ranges (#1853/#2089) and unplanned disconnection (#2087), consensus-call highlight (draft-20 closed, -21 opened).
- [[moq-cmsf]]: #33 highlight records Law's agreement and Simon's suggested text.
- [[interim-meetings]]: interim-32 agenda.
- [[interop-runner]]: Dec-12 Latest; Dec-10 and Dec-11 folded into the Prior paragraph.
- [[moq-dev]]: new highlight on post-0.22 pruning and kuic multipath; 0.22.3 patch train.
- [[moqtail]]: Components bullet for the player elements.
- [[tobbe-einarsson]]: LOCMAF -02 and the proposed design-team lead role.
- [[discussions-2026-12]]: new section *Activity (Dec 10–12)*. [[index]]: LOCMAF row and digest summary.
- [[log]]: this entry.

**Key findings**:
- *The LOCMAF venue question has a proposed answer.* The IETF would specify the content coding in an open design team with MPEG experts, while MPEG looks at ISOBMFF additions and a possible CMAF profile. It is still a proposal, with feedback invited before and at the Dec-14 interim.
- *The WG is ratifying old diffs before draft-24.* The draft-20 call closed and the editorial -21 call runs to Jan-4, with -22 next, while the January target remains draft-24.
- *CMSF drops in-track header changes.* With Law agreeing, `cmaf` tracks are limited to `inline` and `track-property` init data, so DRM key rotation cannot rely on a new header per Group.
- *Most of the interop drop is endpoint outages, not regressions.* quiche-moq's remote endpoint stopped answering; oracle-relay and aiomoqt-relay dipped for one night and came back.

# 2026-12-10 — Fill-fetch and SWITCH_FROM review; CMSF header debate

**TL;DR**:
- No new drafts or merges. moq-transport review: Jennings requests changes on #2069; Simon finds a fill-failure gap in #2070.
- Marzot's #2086 allows provisional session-level track names. Einarsson backs Simon on CMSF #33: one CMAF header per track.
- **Implementations**: moq-dev 8 merges (+10.3k/−1.5k), kuic multipath route (#11208), no tag; moqtail `perf` load test (#522).
- **Interop**: Dec-10 = 432/333/51 of 831 (52.0%), −0.2 pt vs Dec-09; Red5 remote relay 8 → 0 passing cells.

**Operation**: Update (manual; window Dec-09 17:30 UTC → Dec-10 10:00 UTC)
**Sources**:
- Slack: **checked**, Dec-09 17:30 UTC → Dec-10, all six channels plus `is:thread after:2026-12-08`. `#moq`: two replies in afrind's GOAWAY vs REQUEST_UPDATE thread (Marzot 18:50 UTC, afrind 20:31 UTC). Other channels quiet.
- IETF Datatracker: no new or revised MoQ draft (no `new_revision` event for a `moq` document since Dec-09 17:00 UTC). interim-31: still no minutes. interim-32 (Dec-14): agenda document still reads "TBD". draft-cenzano-moq-media-interop: still -03 (expired).
- Mailing list: nothing after Law's Dec-09 visa-letter message.
- GitHub `moq-wg`: moq-transport: no merge. New PR [#2086](https://github.com/moq-wg/moq-transport/pull/2086) (Marzot, provisional registrations for session-level track names, fixes #2082). [#2069](https://github.com/moq-wg/moq-transport/pull/2069): Swett commit `cdd8598` clarifying which REQUEST_UPDATEs reset a fill; Jennings CHANGES_REQUESTED (Dec-09 23:43 UTC); Suhas suggestion. [#2070](https://github.com/moq-wg/moq-transport/pull/2070): Suhas and Simon review thread (Dec-09 21:17 → Dec-10 07:09 UTC). cmsf: four review comments by Einarsson on [#33](https://github.com/moq-wg/cmsf/pull/33) (Dec-09 21:24–22:02 UTC). msf, loc, secure-objects, privacy-pass, catalog-format, moq-operations: flat.
- GitHub implementations:
  - **moq-dev/moq**: 8 merges (+10,294/−1,510), no release (moq-relay v0.22.1 stands). [#11208](https://github.com/moq-dev/moq/pull/11208) kuic many-path route for multipath QUIC, RFC 10069 (dawsinb, +3,538/−903); [#11222](https://github.com/moq-dev/moq/pull/11222) backports five stability fixes to `release` (+3,189/−245); [#11221](https://github.com/moq-dev/moq/pull/11221), [#11233](https://github.com/moq-dev/moq/pull/11233), [#11244](https://github.com/moq-dev/moq/pull/11244) lite-06/lite-07 route-claim fixes; [#11234](https://github.com/moq-dev/moq/pull/11234) imports 22 triaged GitHub issues as quests.
  - **moqtail**: [#522](https://github.com/moqtail/moqtail/pull/522) client `perf` mode (+3,329/−1,586, replaces `scripts/perf-test.sh`); client published as a Docker image too; #520/#521 marked ready for review; #508–#510 and #515 labelled `bug`. moq-rs, moq-js, google/quiche moqt, birneee, moqlivemock, warp-player, moqtransport, locmaf: no activity.
- Interop runner: [Dec-10](https://englishm.github.io/moq-interop-runner/results/2026-12-10_001752/report.html) 432/333/51/15 of 831 (52.0%), 22×21, target draft-18, at 247 · ahead 555 · behind 29. Versus Dec-09: 8 pass→fail and 4 fail→timeout, all against red5-moq-relay (remote); 6 fail→pass (moq-net-media-ts → moqx ×3, imquic and quic-zig → moqtail draft-22, aiomoqt → moq-go). moqt-nr relay 0 pass for a sixth night. Runner merges (re-derived with `gh pr list`): none since #228 (Dec-08). Open: #229, #212, #175.
- MoQ Monthly: still #2. Wiki repo issues: none open.

**Pages updated**:
- [[moq-transport]]: `.session` bullet (#2086), Fill-Fetch bullet (#2069 review), SWITCH_FROM bullet (the X/X+10 flow and the fill-failure gap).
- [[moq-cmsf]]: #33 highlight records Einarsson's review.
- [[moqtail]]: new Components bullet for the Rust test client and its `perf` mode.
- [[interop-runner]]: Dec-10 Latest; Dec-09 folded into the Prior paragraph.
- [[interim-meetings]]: interim-32 agenda still TBD as of Dec-10.
- [[discussions-2026-12]]: new section *Activity (Dec 9–10)*. [[index]]: digest summary.
- [[log]]: this entry.

**Key findings**:
- *Fill fetch is close but not settled.* Vasiliev approved #2069, but Jennings blocks it on unclear relay behaviour and on coalescing, which he would rather forbid.
- *SWITCH_FROM's "best effort" needs a failure model.* Simon's walk-through shows the PR handles a relay that is ahead, but a failed fill would leave a gap on both tracks.
- *CMSF's time model for switching is unsettled.* MSF's switch points count Objects, so tracks with different frame rates or GOP lengths break it; Einarsson wants one keyframe per Group in CMSF draft-02 and the question taken to MSF.
- *Red5's remote relay looks like an endpoint outage, not a regression*: every one of its passing pairs failed on both transports in the same night.

# 2026-12-09 — Twelve Curley drafts; moq-dev 0.22.0; moq-uri adopted

**TL;DR**:
- Curley posts 12 individual drafts on Dec-08 (moq-lite-07, hang-04, three new -00s). Chairs adopt moq-uri (Dec-07).
- CMSF #30/#31 merged; Law's #33 aligns CMSF with MSF -02. moq-transport merges #2056 (reserved namespaces).
- **Implementations**: moq-dev 0.22.0 (relay v0.17.19 → v0.22.1), 231 merges; moqtail #519; Eyevinn moqtransport v0.16.0.
- **Interop**: Dec-09 = 434/335/51 of 831 (52.2%), +0.6 pt vs Dec-05; moq-dev-rs relay broke Dec-07, back Dec-09.

**Operation**: Update (manual; window Dec-05 21:37 UTC → Dec-09 17:30 UTC)
**Sources**:
- Slack: **checked**, Dec-05 21:37 UTC → Dec-09, all six channels plus `in:#moq is:thread after:2026-12-04`. `#moq`: 4 more replies in the auth-expiry thread (Gupta, afrind; Dec-05 23:47 → Dec-06 00:10 UTC); Chris Lemmons on the COSE Composite Claims adoption call (Dec-07, also in `#moq-auth-design-team`); afrind on GOAWAY vs REQUEST_UPDATE (Dec-09, no replies). Other channels quiet.
- IETF Datatracker: twelve `draft-lcurley-*` revisions on Dec-08 22:11 UTC: moq-lite-07 (47 pp), cluster-02, e2ee-01, flate-01, hang-04 (29 pp), mpegts-01, solicit-01, timestamp-02, qmux-websocket-01, and new hidden-00, socket-00, namespace-count-00; all saved to `sources/ietf-drafts/` (previous revisions diffed in a scratch directory only). `draft-jennings-moq-uri` state → *Adopted by a WG* (Dec-07). No other MoQ draft. interim-31: still no minutes. interim-32 (Dec-14): agenda still "TBD". draft-cenzano-moq-media-interop: still -03 (expired).
- Mailing list: Westerlund *"Re: WG adoption of draft-jennings-moq-uri-01"* (Dec-07); Secretariat *"Milestones changed"* (Dec-07: WARP milestone → draft-ietf-moq-msf; Privacy Pass milestone → draft-ietf-moq-privacy-pass-auth); weekly GitHub digest (Dec-06); Law *"February Interim - visa letter of invitation"* (Dec-09).
- GitHub `moq-wg`: moq-transport merged [#2056](https://github.com/moq-wg/moq-transport/pull/2056) (Dec-08, closes #1943). New: [#2084](https://github.com/moq-wg/moq-transport/issues/2084) (Duke, out-of-range FETCH objects), [#2085](https://github.com/moq-wg/moq-transport/pull/2085) (afrind, INCLUDE_PROPERTIES=0 needs Track Properties, for #2059). Reviews/comments on #2070 (SWITCH_FROM: Simon, Law, Suhas), #2069 (Vasiliev approved; Suhas), #2083 (Vasiliev, Swett), #2048, #2003, #1681, #1857, #1983; #1853 rebased. cmsf: [#30](https://github.com/moq-wg/cmsf/pull/30) and [#31](https://github.com/moq-wg/cmsf/pull/31) merged (Dec-07); Law's issue [#32](https://github.com/moq-wg/cmsf/issues/32) and PR [#33](https://github.com/moq-wg/cmsf/pull/33) (+540/−53, MSF -02 alignment; Simon reviewed); #29 reply to Jennings. msf, loc, secure-objects, privacy-pass, catalog-format, moq-operations: flat.
- GitHub implementations:
  - **moq-dev/moq**: 231 merges (+1,794,523/−673,379, of which the 0.22.0 cut merge [#10834](https://github.com/moq-dev/moq/pull/10834) is +1.43M/−404k; the other 229: +363.6k/−269.5k). Releases moq-relay **v0.22.0** (Dec-07 01:10 UTC) and **v0.22.1** (Dec-08 07:21 UTC); moq-cli, moq-ffi, libmoq, moq-gst v0.22.0/0.22.1/0.22.2. [#10805](https://github.com/moq-dev/moq/pull/10805) shared 0.22.0 version for 41 packages, [#10757](https://github.com/moq-dev/moq/pull/10757) MIGRATE.md, [#10847](https://github.com/moq-dev/moq/pull/10847) moq-lite-08-wip (opt-in), [#10865](https://github.com/moq-dev/moq/pull/10865) session credential on moq-transport requests, [#10816](https://github.com/moq-dev/moq/pull/10816) live-group FETCH capped at Largest Object, [#11191](https://github.com/moq-dev/moq/pull/11191) drafts aligned for publication, [#10636](https://github.com/moq-dev/moq/pull/10636)/[#10642](https://github.com/moq-dev/moq/pull/10642) CEA-608 caption tracks, [#9598](https://github.com/moq-dev/moq/pull/9598) MP4 import, [#10781](https://github.com/moq-dev/moq/pull/10781) audio rendition languages, [#10858](https://github.com/moq-dev/moq/pull/10858) moq-transcribe; WebVTT/SubRip export ([#10828](https://github.com/moq-dev/moq/pull/10828)) reverted ([#11071](https://github.com/moq-dev/moq/pull/11071)).
  - **moqtail**: [#519](https://github.com/moqtail/moqtail/pull/519) TypeScript API improvements (+596/−171); new [#520](https://github.com/moqtail/moqtail/pull/520)/[#521](https://github.com/moqtail/moqtail/pull/521) (Video.js v10 adapter, Christian Pillsbury); #511 still open. **Eyevinn/moqtransport**: v0.16.0 ([#34](https://github.com/Eyevinn/moqtransport/pull/34), quic-go v0.66.0, webtransport-go v0.14.0). Eyevinn/warp-player: dependency PRs only. google/quiche moqt: one commit (`WireTrackNamespace` constructor). moq-rs, moq-js, birneee, moqlivemock, locmaf: no activity.
- Interop runner: [Dec-06](https://englishm.github.io/moq-interop-runner/results/2026-12-06_001625/report.html) 429/339/51/12 of 831 (51.6%); [Dec-07](https://englishm.github.io/moq-interop-runner/results/2026-12-07_001620/report.html) 417/352/51/11 (50.2%); [Dec-08](https://englishm.github.io/moq-interop-runner/results/2026-12-08_001451/report.html) 427/342/51/11 (51.4%); [Dec-09](https://englishm.github.io/moq-interop-runner/results/2026-12-09_001502/report.html) 434/335/51/11 (52.2%), 22×21, target draft-18, at 247 · ahead 555 · behind 29. Runner merges (re-derived with `gh pr list`): #213, #219, #221, #222 (Dec-05), #223 (Dec-06), #225, #227 (Dec-07), #226, #228 (Dec-08). Issues #224 and #220 closed. Open: #229, #212, #175.
- MoQ Monthly: still #2. Wiki repo issues: none open. Nightly job host mbp1 unreachable over SSH (no nightly commits since Dec-05).

**Pages updated**:
- [[moq-lite]], [[moq-hang]], [[moq-timestamp]], [[moq-cluster]], [[moq-solicit]], [[moq-mpegts]], [[moq-flate]], [[moq-e2ee]]: new revisions described; the never-reviewed moq-lite-06 contents summarized; dated blockquotes on moq-lite, moq-hang and moq-timestamp folded into version tables. Corrections: moq-lite -00 to -03 dates, moq-dev #1374 and #2179 closed unmerged, cluster #2585 date, timestamp -01 had no Duration property.
- [[moq-hidden]], [[moq-socket]], [[moq-namespace-count]]: **new pages**.
- [[qmux]]: new section on `draft-lcurley-qmux-websocket-01`. [[moq-timestamp-properties]]: overlap paragraph updated for timestamp-02.
- [[moq-discovery]]: adopted by the WG; old dated blockquotes folded into the Status lineage.
- [[moq-transport]]: `.session` bullet (#2056 merged), Mandatory Track Properties (#2085), fill-fetch (#2048/#2069), new SWITCH_FROM bullet (#2070), consensus-call deadline passed.
- [[moq-cmsf]]: #30/#31 merged; new highlights for #33 (MSF -02 alignment) and #29 (capability preflight).
- [[moq-c4m]]: COSE Composite Claims dependency and its adoption call.
- [[moq-dev]]: new top highlight for 0.22.0 and the Dec-08 draft batch; Protocol section states lite-07/lite-08-wip.
- [[moqtransport]]: v0.16.0. [[luke-curley]]: current draft list.
- [[interop-runner]]: Dec-09 Latest, Dec-06–08 Prior; older December cuts shortened; registration notes for #213, #225, #227, #228.
- [[interim-meetings]]: London visa letters; interim-32 agenda still TBD.
- [[discussions-2026-12]]: new section *Activity (Dec 5–9)*. [[index]]: draft rows, digest summary.
- [[log]]: this entry.

**Key findings**:
- *moq-lite and MOQT keep moving apart, and extensions bridge them.* lite-07 names Groups by time, has no FETCH and routes relays itself. The hidden, namespace-count, solicit and cluster drafts bring moq-lite behaviour to MOQT as extensions, which is how moq-dev interoperates.
- *Hang is now a media format spec with broadcast features*: CEA-608 captions, colour and HDR metadata, a composition-offset container for B-frames, and HLS/DASH segment rules. Recording left the draft.
- *moq-dev carries decode time in Group and Object IDs on every moq-transport draft* (timestamp-02). That differs from the property-based timestamp drafts and breaks timed-track interop with older moq-net peers.
- *CMSF's open question is whether the CMAF header may change inside a MOQT track.* Law's #33 allows it per Group, for DRM rotation; Simon argues a CMAF track has exactly one header.
- *The interop dip was a deployment break, not a protocol one.* moq-relay 0.22.0's stricter auth broke the runner's adapter for two nightly runs, and the fixed relay passes more cells than before.

# 2026-12-05 — AI token-streams draft; MSF timeline paging

**TL;DR**:
- New draft-mekuria-moq-moqt-mlm-token-streams-00 (AI tokens over MOQT). MSF #241 pages the media timeline (index property 0x7C).
- `.session` tracks stay (#1682); #2082 asks for an experimental range. Slack auth-expiry thread still open.
- **Implementations**: moq-dev 154 merges (+45.8k/−96.2k), lite-07 final and default (#10595), no tag; moqtail LOCMAF draft-02 (#517).
- **Interop**: Dec-05 = 427/340/50 of 828 (51.6%), −2.2 pt vs Dec-04 (53.8%); moq-wasm joins (+71 cells); moqt-nr relay 20 → 0.

**Operation**: Update (manual; window Dec-03 22:16 UTC → Dec-05 21:37 UTC)
**Sources**:
- Slack: **checked**, Dec-03 22:16 UTC → Dec-05, all six channels plus `in:#moq is:thread after:2026-12-02`. `#moq`: 5 new replies in the auth-expiry thread (Gupta, afrind; Dec-03 23:05 UTC → Dec-05 01:28 UTC). `#moq-interop-runner`: Marzot on merging #95, Sharma asking for reviews of #175 and approving the new report (Dec-04). Other channels quiet.
- IETF Datatracker: [`draft-mekuria-moq-moqt-mlm-token-streams-00`](https://datatracker.ietf.org/doc/draft-mekuria-moq-moqt-mlm-token-streams/) (Dec-04 15:58 UTC, 17 pp), saved to `sources/ietf-drafts/`. No other new or revised draft. interim-31: still no minutes. interim-32 (Dec-14): agenda still "TBD".
- Mailing list: nothing after Zanaty's Dec-02 reply.
- GitHub `moq-wg`: moq-transport: no merge. New issue [#2082](https://github.com/moq-wg/moq-transport/issues/2082) (Marzot, experimental session-level track names), new PR [#2083](https://github.com/moq-wg/moq-transport/pull/2083) (afrind, Section 3 clarifications for #1987–#1989), comments on [#1682](https://github.com/moq-wg/moq-transport/issues/1682) (Altanai, Gurel, afrind); #1985 closed. msf: #236 merged (editorial); new PRs [#240](https://github.com/moq-wg/msf/pull/240) (catalog join text for -23) and [#241](https://github.com/moq-wg/msf/pull/241) (media timeline paging, +131/−23); Law's comment on #235. loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations: flat.
- GitHub implementations:
  - **moq-dev/moq**: 154 merges (+45,759/−96,211), no release (moq-relay v0.17.19 stands). [#10595](https://github.com/moq-dev/moq/pull/10595) finalizes moq-lite-07 and makes it the default, [#10590](https://github.com/moq-dev/moq/pull/10590) drops FETCH on lite-05/06, [#10632](https://github.com/moq-dev/moq/pull/10632) timestamp Object IDs on every moq-transport draft, [#10710](https://github.com/moq-dev/moq/pull/10710) prunes audit snapshots and duplicate tests (−44.5k), [#10686](https://github.com/moq-dev/moq/pull/10686), [#10683](https://github.com/moq-dev/moq/pull/10683) and [#10689](https://github.com/moq-dev/moq/pull/10689) clean up the media, JS and FFI public APIs before 0.22.0, [#9477](https://github.com/moq-dev/moq/pull/9477) one NodeId type (Frando).
  - **moqtail**: [#517](https://github.com/moqtail/moqtail/pull/517) LOCMAF draft-02 (+169/−81), #516 ABR controller in its own package, two dependabot merges; #496 (QMux over WebSocket) and #486 still open. moq-rs, moq-js, google/quiche moqt, birneee, moqlivemock, warp-player, moqtransport: no activity.
- Interop runner: [Dec-04](https://englishm.github.io/moq-interop-runner/results/2026-12-04_002045/report.html) 407/292/50/8 of 757 (53.8%), 21×20. [Dec-05](https://englishm.github.io/moq-interop-runner/results/2026-12-05_001517/report.html) 427/340/50/11 of 828 (51.6%), 22×21, target draft-18, at 281 · ahead 518 · behind 29. Runner merges (re-derived with `gh pr list`): [#95](https://github.com/englishm/moq-interop-runner/pull/95) and [#211](https://github.com/englishm/moq-interop-runner/pull/211) (Dec-04), [#215](https://github.com/englishm/moq-interop-runner/pull/215), [#216](https://github.com/englishm/moq-interop-runner/pull/216), [#217](https://github.com/englishm/moq-interop-runner/pull/217), [#218](https://github.com/englishm/moq-interop-runner/pull/218) (Dec-05). #197 closed unmerged. New open: #219, #221, #222; issues #214, #220.
- MoQ Monthly: still #2. Wiki repo issues: none open.

**Pages updated**:
- [[moq-mlm-token-streams]]: **new page** for the -00 draft.
- [[moq-msf]]: #240 against the known -23 gap; new paragraph on media timeline paging (#241) and the `cat` key proposal.
- [[moq-transport]]: `.session` bullet records #1682 and #2082.
- [[moq-locmaf]], [[moqtail]]: moqtail at LOCMAF draft-02 (packaging 0.4).
- [[moq-dev]]: new top highlight (lite-07 default, timestamp IDs on all drafts). [[moq-lite]]: Implementation paragraph.
- [[interop-runner]]: Dec-05 Latest, Dec-04 Prior; moq-wasm and moq-mbt in the registration history; report redesign merged.
- [[discussions-2026-12]]: new section *Activity (Dec 3–5)*. [[index]]: new draft row, digest summary.
- [[log]]: this entry.

**Key findings**:
- *MSF's media timeline gets a scalable form.* Paging plus an index property removes the unbounded per-Group history, which matters for long events and DVR.
- *LOCMAF 0.4 now has two implementation families* (Eyevinn, moqtail) four days after -02. Shaka and moq-playa remain at 0.3.
- *AI token transport arrives as a MoQ use case from Huawei*, with importance-based dropping at relays as the main argument for MOQT. Its end-of-group text is already behind the Dec-03 Object Flags change.
- *The interop rate drop is not a regression in code.* Dec-05 fell because one hosted relay (moqt-nr) went dark and a new implementation entered at 52% pass.

# 2026-12-03 — Object Flags merged; redundant-publishers draft

**TL;DR**:
- Editors merge six moq-transport PRs: Object Flags on Subgroup Objects (#2067, wire change) and the MTP fixes (#2078/#2005/#2079).
- New draft-simon-moq-redundant-publishers-00, the first Mandatory Track Property user. Slack auth-expiry thread goes on.
- **Implementations**: moq-dev 89 merges (+33.9k/−55.8k), moq-relay v0.17.19; bugs filed on moqtail (#515) and moq-rs (#321).
- **Interop**: Dec-03 = 397/297/50 of 757 (52.4%), +0.7 pt vs Dec-02; oracle-relay recovers; quiche-moq WT still 0.

**Operation**: Update (manual; window Dec-02 12:10 UTC → Dec-03 22:16 UTC)
**Sources**:
- Slack: **checked**, Dec-02 12:10 UTC → Dec-03, all six channels plus `in:#moq is:thread after:2026-12-01`. `#moq`: 9 new replies in the auth-expiry thread (Manu Gupta, afrind, Aman Sharma; Dec-02 18:57 UTC → Dec-03 03:17 UTC). `#moq-interop-runner`: Marzot asked for review of the PR #95 preview (Dec-03); English approved. Other channels quiet.
- IETF Datatracker: [`draft-simon-moq-redundant-publishers-00`](https://datatracker.ietf.org/doc/draft-simon-moq-redundant-publishers/) (Dec-03 14:14 UTC, 17 pp), saved to `sources/ietf-drafts/`. No other new or revised draft. interim-31: still no minutes. interim-32 (Dec-14): agenda still "TBD".
- Mailing list: Zanaty's reply to *"February Interim Details"* (Dec-02 17:04 UTC). Nothing else.
- GitHub `moq-wg`: moq-transport merged [#2005](https://github.com/moq-wg/moq-transport/pull/2005), [#2078](https://github.com/moq-wg/moq-transport/pull/2078), [#2079](https://github.com/moq-wg/moq-transport/pull/2079), [#2057](https://github.com/moq-wg/moq-transport/pull/2057), [#2067](https://github.com/moq-wg/moq-transport/pull/2067) and [#2071](https://github.com/moq-wg/moq-transport/pull/2071) (Dec-03 18:56–19:56 UTC), closing issues #1984, #1939, #1950, #1703, #2032 and #1810. Closed unmerged: #2058 (replaced by #2067) and #1894 (replaced by #2071). Issue [#2081](https://github.com/moq-wg/moq-transport/issues/2081) (multi-version support, Manu Gupta) opened and closed. Comments on #2069 (Swett: keep the fill stream open on PAUSED=1?) and #2072 (Suhas: minor design, not editorial). Swett also refreshed #2033, #2070, #2076, #2077, #1955 and #2068. msf: Law opened issue [#238](https://github.com/moq-wg/msf/issues/238) and PR [#239](https://github.com/moq-wg/msf/pull/239) (VOD catalog example). loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations: flat.
- GitHub implementations:
  - **moq-dev/moq**: 89 merges (+33,853/−55,786). Releases moq-relay v0.17.19 (Dec-02 23:36 UTC) and moq-cli v0.14.20. [#10406](https://github.com/moq-dev/moq/pull/10406) moves VA-API to kodecs-vaapi (−38.1k), [#10179](https://github.com/moq-dev/moq/pull/10179) makes kodecs-h265 the one H.265 parser, [#10184](https://github.com/moq-dev/moq/pull/10184) finishes the E2EE format as `moq-e2ee-01` (+4,447/−3,496), [#10304](https://github.com/moq-dev/moq/pull/10304) raw MPEG-TS passthrough in Hang and MSFTS, [#10343](https://github.com/moq-dev/moq/pull/10343) moq-hls server changes, [#10307](https://github.com/moq-dev/moq/pull/10307) drop accounting through relays, [#10378](https://github.com/moq-dev/moq/pull/10378) and [#10464](https://github.com/moq-dev/moq/pull/10464) kuic work (stream leases, per-path connection IDs).
  - moqtail: issue [#515](https://github.com/moqtail/moqtail/issues/515) from Curley (fill for a group whose head predates the relay's upstream subscription is never answered, draft-22); #511 still open. cloudflare/moq-rs: issue [#321](https://github.com/cloudflare/moq-rs/issues/321) (SUBSCRIBE_OK without LARGEST_OBJECT on a node fed by another node, draft-18). moq-js, google/quiche moqt, birneee, moqlivemock, warp-player, moqtransport: no activity.
- Interop runner: [Dec-03](https://englishm.github.io/moq-interop-runner/results/2026-12-03_002054/report.html) 397/297/50/13 of 757 (52.4%), 21×20, target draft-18, classification unchanged. 19 flips (11 to pass, 5 pass→fail, 3 fail→timeout). No runner merge since #210 (Nov-30; re-derived with `gh pr list`). Open: [#95](https://github.com/englishm/moq-interop-runner/pull/95) rebuilt and approved, new [#212](https://github.com/englishm/moq-interop-runner/pull/212) (pill counts, negotiated-version parsing) and [#213](https://github.com/englishm/moq-interop-runner/pull/213) (moqx relay prefers draft-22), #211.
- MoQ Monthly: still #2. Wiki repo issues: none open.

**Pages updated**:
- [[moq-redundant-publishers]]: **new page** for the -00 draft.
- [[moq-transport]]: new top Recent Highlight (Object Flags and the Dec-03 merges); the End-of-Group, Mandatory Track Properties and Range Filters bullets under *Not in -23* record the outcomes.
- [[interop-runner]]: Dec-03 is the Latest cut; Dec-02 → Prior, Dec-01 → Earlier; #95/#212/#213 noted.
- [[gwendal-simon]] (organization Quortex, new draft), [[steven-riedl]] (co-author).
- [[discussions-2026-12]]: new section *Activity (Dec 2–3)*. [[index]]: new draft row, digest summary.
- [[log]]: this entry.

**Key findings**:
- *Subgroup streams change on the wire in draft-24.* Per-Object flags replace three header type bits, so every draft-23 parser of SUBGROUP_HEADER objects needs an update. The Option C compromise from interim-30 is dropped.
- *Mandatory Track Properties now have a user and a rule set.* The redundant-publishers draft arrived the same day the per-property Setup Option and MUST-refuse text merged.
- *Redundant publishers is a media-operations feature.* It brings redundant-encoder failover at Group granularity to MoQ relays, with at most one truncated Group per failure and nothing new for single-session players beyond a Setup Option.
- *Auth expiry is unresolved.* The open point is now whether a relay must keep an expiry timer for subscriptions after the PUBLISH_NAMESPACE request that authorized them has closed.

# 2026-12-02 — LOCMAF -02; moq-operations repo opens

**TL;DR**:
- LOCMAF -02 (packaging 0.4, MSF -02 alignment). Frindell opens moq-wg/moq-operations; MTI properties stay with text fixes (#2078).
- Slack: afrind asks whether subscriptions spawned under an expired PUB_NS/SUB_TRACKS token must end; Sharma argues they should.
- **Implementations**: moq-dev 69 merges (+25.7k/−113.3k, codecs moved to kodecs), no relay tag; moqlivemock v0.20.1, warp-player v0.18.1.
- **Interop**: Dec-02 = 391/303/50 of 757 (51.7%), −0.9 pt vs Dec-01; remote flips (oracle, moqtail, red5); quiche-moq WT still 0.

**Operation**: Update (manual; window Dec-01 08:42 UTC → Dec-02 12:10 UTC)
**Sources**:
- Slack: **checked**, Dec-01 08:42 UTC → Dec-02, all six channels plus `in:#moq is:thread after:2026-11-30`. `#moq`: Einarsson announced LOCMAF -02 and plans for MPEG's Dec-16 file-format meeting (Dec-01). afrind asked the auth design team whether subscriptions spawned under an expired PUBLISH_NAMESPACE or SUBSCRIBE_TRACKS must be ended; 11 replies with Aman Sharma (Dec-01/02). Marzot found the interim-31 recording on YouTube. Other channels quiet.
- IETF Datatracker: [`draft-einarsson-moq-locmaf-02`](https://datatracker.ietf.org/doc/draft-einarsson-moq-locmaf/) (Dec-01 09:43 UTC, 46 pp). interim-31 recording and chatlog posted; no minutes yet.
- Mailing list: Frindell *"moq-operations repo"* (Dec-01). Nothing else after Duke's Nov-30 February interim mail.
- GitHub `moq-wg`: no merge. moq-transport: afrind opened [#2078](https://github.com/moq-wg/moq-transport/pull/2078) (a Setup Option per Mandatory Track Property; MUST refuse) and [#2079](https://github.com/moq-wg/moq-transport/pull/2079) (rename to UNSUPPORTED_MANDATORY_TRACK_PROPERTY), updated [#2005](https://github.com/moq-wg/moq-transport/pull/2005), recorded the Nov-30 MTP decision on #1984, moved #1692/#1693 to moq-operations and parked #1683 and #1939. Comments on #1999 and #2052 (Jennings: REDIRECT to a hostname, not a URI), #2059 (INCLUDE_PROPERTIES=0 rule; Simon wants it per publisher) and #2075 (Zanaty). cmsf: Einarsson opened [#30](https://github.com/moq-wg/cmsf/pull/30) (MSF -02 references without LOCMAF) and [#31](https://github.com/moq-wg/cmsf/pull/31) (DASH-IF Clear Key system ID) and updated #27. msf, loc, secure-objects, privacy-pass, catalog-format: flat.
- GitHub implementations:
  - **moq-dev/moq**: 69 merges (+25,706/−113,305). Releases moq-cli v0.14.19, moq-ffi v0.4.29, libmoq v0.6.28, obs-moq v0.6.28 (Dec-01 ~19:20–19:57 UTC); no moq-relay tag after v0.17.18. Codec and ingest crates moved to moq-dev/kodecs: [#10050](https://github.com/moq-dev/moq/pull/10050) Opus (−38.9k), [#10055](https://github.com/moq-dev/moq/pull/10055) NVENC (−32.7k), [#10053](https://github.com/moq-dev/moq/pull/10053) RTMP (−14.1k), [#10052](https://github.com/moq-dev/moq/pull/10052) V4L, [#10054](https://github.com/moq-dev/moq/pull/10054) H.264 parsing. Also [#9969](https://github.com/moq-dev/moq/pull/9969) reconciles the net/clock APIs before 0.22 (+5,389/−3,554), [#10112](https://github.com/moq-dev/moq/pull/10112) permanent skip vs retryable abort instead of per-group error codes, [#10138](https://github.com/moq-dev/moq/pull/10138) splits lite-07 SUBSCRIBE_DROP into DROP/SKIP/OLD, [#10130](https://github.com/moq-dev/moq/pull/10130) session liveness from idle timeout and PING, [#9817](https://github.com/moq-dev/moq/pull/9817) adds the `draft-lcurley-moq-socket` source (not on the datatracker).
  - **Eyevinn/moqlivemock**: v0.20.0 (MSF draft-02 catalogs [#182](https://github.com/Eyevinn/moqlivemock/pull/182), LOCMAF 0.4 [#181](https://github.com/Eyevinn/moqlivemock/pull/181)) and v0.20.1 (DASH-IF Clear Key system ID [#185](https://github.com/Eyevinn/moqlivemock/pull/185), [#184](https://github.com/Eyevinn/moqlivemock/pull/184)). **Eyevinn/warp-player**: v0.18.0 ([#227](https://github.com/Eyevinn/warp-player/pull/227), [#223](https://github.com/Eyevinn/warp-player/pull/223), [#224](https://github.com/Eyevinn/warp-player/pull/224), [#225](https://github.com/Eyevinn/warp-player/pull/225)) and v0.18.1 ([#230](https://github.com/Eyevinn/warp-player/pull/230)). Eyevinn/locmaf v0.3.0.
  - cloudflare/moq-rs: [#319](https://github.com/cloudflare/moq-rs/pull/319) priority-inversion fix for Quinn (open). moqtail: #511 SSTS backpressure (open), a dependabot PR. moq-js, google/quiche moqt, birneee, moqtransport: no activity.
- Interop runner: [Dec-02](https://englishm.github.io/moq-interop-runner/results/2026-12-02_001911/report.html) 391/303/50/13 of 757 (51.7%), 21×20, target draft-18, classification unchanged. 15 flips, all on remote endpoints. No runner merge since #210 (Nov-30). New open PR [#211](https://github.com/englishm/moq-interop-runner/pull/211) registers moq-wasm (client and relay).
- MoQ Monthly: still #2. Wiki repo issues: none open.

**Pages updated**:
- [[moq-locmaf]]: -02 in the header, Status, implementation reports (Eyevinn at 0.4) and Recent Highlights (8 bullets); MPEG meeting date set to Dec-16; CMSF #27 described as still open, with #30 as the alternative.
- [[moq-cmsf]]: #27 marked pending, #30 noted; new paragraph on the Clear Key system ID (#31).
- [[moq-transport]]: Mandatory Track Properties bullet records the Nov-30 decision and #2078/#2005/#2079/#2059.
- [[moqlivemock]]: Latest tag and packaging lines; new top highlight for v0.20.0/v0.20.1. [[warp-player]]: v0.18.0/v0.18.1 in Status.
- [[moq-dev]]: Rust Packages notes the move of codec crates to moq-dev/kodecs.
- [[interop-runner]]: Dec-02 is the Latest cut; Dec-01 → Prior, Nov-29 → Earlier.
- [[interim-meetings]]: interim-31 row gets the follow-up outcomes and the recording link.
- [[discussions-2026-12]]: **new page**, first section *Activity (Dec 1–2)*. [[index]]: LOCMAF row and the new digest.
- [[log]]: this entry.

**Key findings**:
- *Mandatory Track Properties survived.* afrind's IETF 127 deadline passed with Simon's redundant-publishers example on the table, and the WG kept the wire unchanged. The remaining work is editorial: declare support with a Setup Option and refuse otherwise.
- *Auth expiry is the next auth-design question.* A PUBLISH_NAMESPACE token can expire while subscriptions it enabled are still flowing, and the spec does not say whether the relay must end them.
- *LOCMAF 0.4 splits the implementations for now.* Eyevinn is at 0.4; Shaka, moq-playa and moqtail are at 0.3, and Shaka skips other versions.

# 2026-12-01 — Nov-30 interim; February interim in London

**TL;DR**:
- Nov-30 interim: Duke favours one fill per SUBSCRIBE (#2069); Swett splits Gone status into #2077 and shelves #2068.
- February interim set for Akamai London, Feb 8–11 (interop from 13:00 Monday). afrind explains `.session` tracks on Slack.
- **Implementations**: moq-dev 132 merges, no tag, nearing the 0.22 cut (#10064 kio 0.7.0 +13.0k, #9965). Rest quiet.
- **Interop**: Dec-01 = 400/297/50 of 757 (52.8%), −1.0 pt vs Nov-29; the quiche-moq WebTransport relay stopped passing.

**Operation**: Update (manual; window Nov-29 17:35 UTC → Dec-01 08:42 UTC)
**Sources**:
- Slack: **checked**, Nov-29 17:35 UTC → Dec-01, all six channels plus `in:#moq is:thread after:2026-11-28`. `#moq`: Aman Sharma asked who issues visa letters for the Feb 8–11 London interim, and Duke said to ask Will (Nov-30). Giovanni Marzot asked about `.session` namespaces, and afrind replied in the thread (Nov-30). Other channels quiet.
- IETF Datatracker: no new or revised draft. interim-2026-moq-31 materials: [issues/PRs slides](https://datatracker.ietf.org/meeting/interim-2026-moq-31/materials/slides-interim-2026-moq-31-sessa-moqt-issues-and-prs-1130-00), chair slides, [chatlog](https://datatracker.ietf.org/meeting/interim-2026-moq-31/materials/chatlog-interim-2026-moq-31-202611300930-00), bluesheets, recording. No minutes yet. interim-2026-moq-32 is on the datatracker for Dec-14.
- Mailing list: Duke *"February Interim Details"* (Nov-30). Nothing else after the Nov-29 digest.
- GitHub `moq-wg`: no merge and no new issue. moq-transport: Swett opened [#2077](https://github.com/moq-wg/moq-transport/pull/2077) (Gone Object Status for subscriptions, split from #2067, fixes #2034) and pushed new commits to #2067, #2069, #2070, #2076, #2033 and #1955 (Nov-30). He commented on [#2068](https://github.com/moq-wg/moq-transport/pull/2068) that OBJECT_STREAM is likely not worth doing. Duke commented on [#2076](https://github.com/moq-wg/moq-transport/pull/2076) that it breaks joins on non-increasing Group IDs. afrind commented on [#1999](https://github.com/moq-wg/moq-transport/issues/1999) about redirect scope. msf, loc, secure-objects, privacy-pass, cmsf, catalog-format: flat.
- GitHub implementations:
  - **moq-dev/moq**: 132 merges (+69.7k/−26.9k), **no tag** after v0.17.18. Largest: [#10064](https://github.com/moq-dev/moq/pull/10064) publishes kio 0.7.0 ahead of the 0.22.0 cut (+13,030/−1,859), [#10073](https://github.com/moq-dev/moq/pull/10073) audits the 0.22 migration notes (+6.4k), [#9961](https://github.com/moq-dev/moq/pull/9961) makes `track::Producer` append-only (+4,851/−1,864), [#9967](https://github.com/moq-dev/moq/pull/9967) moq-net writes take a Frame, [#9965](https://github.com/moq-dev/moq/pull/9965) keys datagram tracks by timestamp instead of sequence, [#9954](https://github.com/moq-dev/moq/pull/9954) treats lite-05/06 copies as untimed and deletes Rekey, [#9996](https://github.com/moq-dev/moq/pull/9996) first publishes moq-quic, moq-congestion and moq-opus as kuic, kongest and kopus, [#10075](https://github.com/moq-dev/moq/pull/10075) proves the lite-07 timestamp arithmetic.
  - warp-player: two dependabot PRs opened (#221, #222). cloudflare/moq-rs, moq-js, moqtail, google/quiche moqt, birneee, moqlivemock, moqtransport: no activity.
- Interop runner: [Nov-30](https://englishm.github.io/moq-interop-runner/results/2026-11-30_001718/report.html) 406/292/50/9 of 757 (53.6%); [Dec-01](https://englishm.github.io/moq-interop-runner/results/2026-12-01_002143/report.html) 400/297/50/10 (52.8%), 21×20, target draft-18, classification unchanged. The quiche-moq remote-WebTransport column went from 7 passing cells to 0, while its Docker cells held at 8. Merged: [#210](https://github.com/englishm/moq-interop-runner/pull/210) (stitcher-moq clients to the moq-relay 0.17.18 train, Nov-30 22:47 UTC). Open: #209, #197 (updated Nov-30), #175, #158.
- MoQ Monthly: not re-checked (still #2 on Nov-29). Wiki repo issues: none open.

**Pages updated**:
- [[interim-meetings]]: interim-31 marked held, with the topics and chat positions; Dec-14 row named interim-2026-moq-32; February row gets the London venue and 13:00 interop start.
- [[moq-transport]]: new Key Concepts bullet on session-level (`.session`) tracks.
- [[moq-dev]]: timestamp highlight extended with timestamp-keyed datagram tracks and untimed lite-05/06 copies.
- [[interop-runner]]: Dec-01 is the Latest cut; Nov-29 → Prior, Nov-27 → Earlier.
- [[discussions-2026-11]]: new top section *Activity (Nov 29–Dec 1)*. [[index]]: `last_updated` bumped.
- [[log]]: this entry.

**Key findings**:
- *Fill fetch is heading for "one at a time".* The chairs and editors framed #2069 and #2076 as simplifications, and nobody at the interim offered a concrete use case for several concurrent fills. The open cost is joins on tracks whose Group IDs don't increase.
- *Subscriptions are catching up with FETCH on object state.* #2077 lets a live subscription say an object is Gone, which a player or relay needs to tell a deliberate gap from loss.
- *Most of the interop drop is one hosted endpoint.* All of quiche-moq's remote WebTransport cells failed or timed out on Dec-01, while its Docker cells were unchanged.
