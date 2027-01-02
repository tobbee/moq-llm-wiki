---
title: Wiki Log
tags: [log, maintenance]
date: 2026-04-14
last_updated: 2027-01-02
status: current
---

Chronological record of all ingestions, queries, and maintenance operations.

**Earlier months**: [[log-2026-12|December 2026]] · [[log-2026-11|November 2026]] · [[log-2026-10|October 2026]] · [[log-2026-09|September 2026]] · [[log-2026-08|August 2026]] · [[log-2026-07|July 2026]] · [[log-2026-06|June 2026]] · [[log-2026-05|May 2026]] · [[log-2026-04|April 2026]]

# 2027-01-02 — moq-lite-08 drops FETCH; a hosted relay refuses

**TL;DR**:
- No WG activity since Dec-28: no merges, drafts, list mail or Slack; one information request on #1999.
- moq-dev revises the unpublished moq-lite-08 again: one SUBSCRIBE replaces FETCH (#14996).
- **Implementations**: moq-dev 289 merges; moqlivemock #193/#194 (+1,716/−68); quiche 2 commits; moqtail opens 7 relay/client PRs.
- **Interop**: Jan-02 = 436/350/52 of 851 (51.2%), +9 cells vs Dec-28; Cloudflare's draft-18 relay lost 15 on Dec-29.

**Operation**: Update (manual; window Dec-28 17:17 UTC → Jan-02 12:31 UTC). No nightly-job commit has reached `main` since Dec-23.
**Sources**:
- Slack: **checked**, Dec-28 17:17 UTC → Jan-02 about 12:35 UTC. `#moq`, `#moq-rs`, `#moq-js`, `#libquicr`, `#moq-interop-runner` and `#moq-auth-design-team` were empty. Workspace-wide `is:thread after:2026-12-27`: no results.
- IETF Datatracker (`tools/ietf_activity.py`): 196 `new_revision` events, none for MoQ documents; no meeting materials.
- Mailing list: no messages dated Dec-28 or later.
- GitHub `moq-wg` (`tools/gh_activity.py --comments`): one comment on [#1999](https://github.com/moq-wg/moq-transport/issues/1999). msf, loc, secure-objects, privacy-pass, cmsf, catalog-format, moq-operations: no activity.
- GitHub implementations: moq-dev 289 merges, no release (most titles listed, 12 descriptions read at least in part). moqlivemock merged [#193](https://github.com/Eyevinn/moqlivemock/pull/193) and [#194](https://github.com/Eyevinn/moqlivemock/pull/194); release PR [#195](https://github.com/Eyevinn/moqlivemock/pull/195) open. moqtail: two README commits, ten PRs and one issue opened ([#531](https://github.com/moqtail/moqtail/pull/531) to [#541](https://github.com/moqtail/moqtail/issues/541)), of which #531 was closed. moq-rs: new [#325](https://github.com/cloudflare/moq-rs/pull/325), comments on #242 and #245. google/quiche (`quiche/quic/moqt`): two commits by Duke. moq-js, quiche_moq, warp-player, moqtransport, locmaf and locmaf-id: no activity.
- Interop runner (`tools/interop.py`): five new runs, Dec-29 to Jan-02, each diffed against the previous one; all 44 moq-net-media-ts logs of each run searched for TSDuck's notice; logs read for the cells of moq-rs-draft-18, moq-mbt and aiomoqt-relay that changed. Runner PRs: none merged, thirteen open; [#237](https://github.com/englishm/moq-interop-runner/pull/237) and [#238](https://github.com/englishm/moq-interop-runner/pull/238) are new.
- MoQ Monthly: archive lists #0–#2, no new issue.
- Wiki repo issues and PRs: none open.

**Pages updated**:
- [[moq-lite]]: -08 without FETCH. [[moq-dev]]: what 0.23 removes and adds.
- [[moqlivemock]]: public relay option, metrics, v0.21.0 in preparation. [[moq-rs]]: hosted relay refusing publishers. [[quiche-moq]]: INVALID_RANGE.
- [[interop-runner]]: Jan-02 Latest; Dec-28 to Jan-01 into Prior.
- [[discussions-2027-01]]: new page, *Activity (Dec 28–Jan 2)*. [[index]]: link to it. [[log]]: this entry; December moved to [[log-2026-12]].

**Key findings**:
- *One hosted relay hides real progress.* Cloudflare's draft-18 endpoint went from 17 to 2 passing cells overnight, while its Docker image is unaffected, which points at the deployment rather than the code. Neither the Slack channels nor the cloudflare/moq-rs issues mention it.
- *TSDuck's notice costs a varying number of cells*, 21 to 28 a night, so it also blurs night-to-night comparisons. The fix is runner [#238](https://github.com/englishm/moq-interop-runner/pull/238).
- *moq-lite-08 is still moving.* The FETCH stream described here on Dec-28 lasted two days.
