---
title: "Discussions - January 2027"
tags: [discussions, slack, github, mailing-list]
date: 2027-01-02
last_updated: 2027-01-02
status: current
---

Summary of active discussions in the MOQ ecosystem during January 2027. December, including the Dec-14 interim, lives in [[discussions-2026-12]].

# Activity (Dec 28–Jan 2): moq-lite-08 drops FETCH; Cloudflare's draft-18 relay refuses publishers

**Specifications.** The WG is still on holiday: no merges, PRs or drafts, no mailing-list messages and no Slack messages in the MoQ channels. The one comment, on [#1999](https://github.com/moq-wg/moq-transport/issues/1999) (redirects to another namespace), only asked for more information.

**moq-dev.** 289 merges towards 0.23, and no release; 0.22.11 is still the latest. [[luke-curley|Curley]] revised the unpublished [[moq-lite|moq-lite-08]] again, two days after its redesign: `FETCH` is gone, and a single `SUBSCRIBE` delivers live and historical Groups, each on its own stream ([#14996](https://github.com/moq-dev/moq/pull/14996)). The experimental Rattle crates follow it, and their test node also speaks the older moq-lite versions and moq-transport ([#15092](https://github.com/moq-dev/moq/pull/15092)). Everything deprecated in 0.22 was removed ([#15015](https://github.com/moq-dev/moq/pull/15015)), and standalone relays stop publishing stats as broadcasts ([#15045](https://github.com/moq-dev/moq/pull/15045)). See [[moq-dev]].

**moqtail.** [[zafer-gurel|Gürel]] opened seven relay and client PRs on Dec-31, none merged yet. Most come from load tests with thousands of subscribers on AWS:

- SUBSCRIBE no longer walks every client to find a publisher ([#533](https://github.com/moqtail/moqtail/pull/533)). In his test, all 16,000 subscribers connected, against about 14,000 before.
- New settings for large relays ([#537](https://github.com/moqtail/moqtail/pull/537)) let the operator choose CUBIC instead of BBR and lower the default request-stream limit from 10,000 to 100.
- Objects of a busy track no longer queue behind an async lock, which stalled one of three runs with 52,000 subscribers ([#538](https://github.com/moqtail/moqtail/pull/538)).
- Mesh relays can prove who they are with certificates ([#540](https://github.com/moqtail/moqtail/pull/540)). Today any client that sends a Hop ID is treated as a peer, and a later release would require an explicit opt-in to keep that ([#541](https://github.com/moqtail/moqtail/issues/541)).
- Plugin hooks let custom code authorize requests and see tracks and objects ([#535](https://github.com/moqtail/moqtail/pull/535)).

**Other implementations.** Eyevinn's [[moqlivemock]] can run its relay on a public address, where only the configured upstream may publish ([#194](https://github.com/Eyevinn/moqlivemock/pull/194)), and exports Prometheus metrics ([#193](https://github.com/Eyevinn/moqlivemock/pull/193)); v0.21.0 is being prepared ([#195](https://github.com/Eyevinn/moqlivemock/pull/195)). google/quiche added the INVALID_RANGE reset code and clamps relative Location filters that overflow ([[quiche-moq]]). On [[moq-rs]], kkroo of Blockcast asked for namespace-scoped tokens signed by the customer ([#242](https://github.com/cloudflare/moq-rs/issues/242)) and usage figures per token ([#245](https://github.com/cloudflare/moq-rs/issues/245)) on Cloudflare's hosted relays, and [#325](https://github.com/cloudflare/moq-rs/pull/325) would let `moq-pub` publish Opus.

**Interop.** Jan-02 read 436/350/52 of 851 (51.2%), up from 48.2% on Dec-29, when Cloudflare's hosted draft-18 relay began refusing publishers and lost 15 cells. New moq-mbt versions and a fix in the aiomoqt relay won back more than that. Einarsson opened [#238](https://github.com/englishm/moq-interop-runner/pull/238) for the TSDuck notice, which still costs 22 cells, and rainliu asked to register moq-rs/moq ([#237](https://github.com/englishm/moq-interop-runner/pull/237)). See [[interop-runner]].
