---
title: "MoQ Cluster Extension"
tags: [draft, transport, extension, relay, clustering, individual]
date: 2026-08-05
last_updated: 2026-12-09
status: current
draft_version: "02"
ietf_url: "https://datatracker.ietf.org/doc/draft-lcurley-moq-cluster/"
---

**draft-lcurley-moq-cluster-02** | Individual submission (not WG-adopted) | posted **2026-12-08** | 13 pages | Informational | expires 2027-06-11 | [Datatracker](https://datatracker.ietf.org/doc/draft-lcurley-moq-cluster/)

**Author**: [[luke-curley|Luke Curley]] (kixelated@gmail.com)
**Extends**: [[moq-transport]] (references draft-23; NAMESPACE framing also covers earlier drafts)
**Implementations**: [[moq-dev]] (Rust and TypeScript), [[openmoq]] moqx and moq5 (at -01)
**Previous revisions**: -01 (2026-09-21, 14 pages), -00 (2026-08-04, 10 pages)

# Abstract

The draft defines a clustering extension for [[moq-transport|MoQ Transport]] for building a mesh of relays. Each namespace advertisement carries the list of Hop IDs it has passed through (HOP_PATH) and the accumulated path cost (ROUTE_COST). Receivers use HOP_PATH to prevent loops and ROUTE_COST to choose between paths. Each endpoint also declares its own Hop ID at setup, so a relay never advertises or serves a path back through the peer it came from.

The motivation: plain moq-transport does not carry enough metadata to forward advertisements across a mesh. Naive forwarding loops, and a relay that hears one namespace from several peers has no metric to choose between them.

# Wire Elements (-02)

| Name | Kind | Key | Value |
|---|---|---|---|
| HOP_ID | Setup Option | 0x40B54 | the sender's Hop ID (varint) |
| RELAY_COST | Setup Option | 0x40B56 | the sender's egress link cost (varint; absent = 1, 0 = free link) |
| HOP_PATH | Message Parameter | 0x40B57 | ordered Hop IDs, original publisher first; 1 to 32 entries |
| ROUTE_COST | Message Parameter | 0x40B58 | accumulated path cost (absent = 0) |

- The extension is negotiated on a session when both endpoints send HOP_ID. Every PUBLISH_NAMESPACE and NAMESPACE must then carry HOP_PATH.
- HOP_PATH and ROUTE_COST go on PUBLISH_NAMESPACE, REQUEST_UPDATE and NAMESPACE. Before moq-transport draft-23, NAMESPACE has no parameters, so the extension appends a parameter block to it. Draft-23's NAMESPACE carries them in its own block.
- Key parity matters: HOP_PATH is odd (length-prefixed bytes); the other three are even (bare varints).
- PUBLISH carries no cluster parameters.

# How It Works

- **Hop IDs**: 64-bit values, unique across the mesh (random or configured). **Hop ID 0 means "no identity"**. It is used by endpoints that did not negotiate the extension or that withhold their identity. Duplicate 0 entries are not a loop. A link whose integer encoding cannot carry a 64-bit Hop ID sends 0. A receiver may assign a local ID to a peer that declared 0, but only for its own filtering, never written into HOP_PATH.
- **Forwarding**: a relay appends its own Hop ID to HOP_PATH and discards any advertisement that already contains its own non-zero Hop ID. A relay that cannot append within 32 entries does not forward that path. When bridging a peer without the extension, the relay starts HOP_PATH as `[0, own_hop_id]`.
- **Cost**: before using or forwarding an advertisement, a relay adds the sender's RELAY_COST to ROUTE_COST, saturating rather than wrapping. A publisher seeds 0 for content it is producing, or a higher value for on-demand content such as a standby transcoder. A relay must not lower ROUTE_COST because it already caches or carries the namespace.
- **Updates**: a PUBLISH_NAMESPACE is updated with REQUEST_UPDATE; a NAMESPACE is re-sent on the same SUBSCRIBE_NAMESPACE stream. An update must not change the first HOP_PATH entry (the original publisher). To switch publishers, the sender withdraws and advertises again.
- **Exclusion**: an endpoint never advertises a path, or sends a subscription along a path, whose HOP_PATH contains the peer's Hop ID. It advertises the best remaining path, so a peer whose own copy is active still learns a standby path for failover.
- **Resolution**: a request is resolved against the longest covering prefix. Every refusal is terminal. Within that prefix, paths rank as follows: sessions without GOAWAY, then paths without a 0 entry, then lowest ROUTE_COST, then shortest HOP_PATH, then the longest-held path.
- **One namespace, one broadcast**: a publisher must not reuse a namespace for different content. Several publishers of one namespace are redundant copies whose groups form one sequence. A receiver may fail over between them, continuing from the first object the subscriber lacks. Compare [[moq-redundant-publishers]], a separate individual draft that handles redundant encoders in moq-transport by other means.
- **Track delivery**: because PUBLISH cannot be loop-checked, relays should not forward PUBLISH to cluster peers. Tracks cross the mesh by SUBSCRIBE or FETCH. A relay may list a peer's tracks with SUBSCRIBE_TRACKS, requesting them paused until something reads them.

# Changes in -02 (from -01)

- **The warm discount is removed**. In -01, a relay carrying a namespace advertised ROUTE_COST 0 to attract subscribers to its warm copy. Now ROUTE_COST describes the path only, and lowering it is forbidden. The draft says the discount let two relays carrying copies underbid each other's sources and form pull loops. The re-parenting tie-break and the standby seed bounds (H × C, 2^32) that came with it are also gone.
- **Publisher identity is simplified**. -01 treated advertisements with the same first Hop ID as one publisher, and switching between different publishers as a discontinuity. -02 says a namespace names one broadcast whoever serves it, so failover between any of its advertisements is allowed. Failover resumes at the first missing object, not at a group boundary.
- **Limits**: Hop IDs span 64 bits (0 is substituted where an encoding cannot carry one). HOP_PATH has at most 32 entries. A RELAY_COST of 0 must be accepted.
- **Resolution rules restated** without the external `draft-lcurley-moq-pattern` reference. NO_CAPACITY and its single retry are gone; capacity is signalled only by withdrawing or re-pricing an advertisement. Sessions that sent GOAWAY rank last.
- **A receiver must accept a new PUBLISH_NAMESPACE** that arrives before the old one's cancellation. A receiver may close the session over an update that changes the first HOP_PATH entry.
- **PUBLISH is excluded from the mesh**. The draft aligns NAMESPACE framing (vi64 Length, draft-23 parameter block) and the paused SUBSCRIBE_TRACKS guidance with moq-transport draft-23. It adds an Implementation Status section.

# Changes in -01 (2026-09-21, from -00)

- RELAY_HOPS was renamed HOP_ID and moved to the even key 0x40B54, so its value is a bare varint.
- PUBLISH_NAMESPACE updates use REQUEST_UPDATE instead of a repeated PUBLISH_NAMESPACE.
- Hop ID 0 handling: bridging writes 0 for an upstream with no HOP_PATH. Assigned identities are local only. Paths without 0 rank first.
- A session advertises a namespace at most once and serves a subscription from one source at a time. Advertisements are prefixes resolved by longest match.

# Implementation Status (as listed in -02)

- **[[moq-dev]]**: Rust `moq-net` implements -02 over moq-transport drafts 18, 20 and 22, with draft-23 opt-in. TypeScript `@moq/net` declares HOP_ID and RELAY_COST and ranks cluster advertisements with loop detection, but does not forward. moq-dev first implemented the extension over moq-transport in [#2629](https://github.com/moq-dev/moq/pull/2629) (merged 2026-08-05).
- **[[openmoq]] moqx**: C++ relay on [[moxygen]], implementing -01 over moq-transport draft-18.
- **[[openmoq]] moq5**: C library, implementing -01 on moq-transport draft-22.
- The draft lists two wire-visible differences from -01: both openmoq implementations lower ROUTE_COST to 0 for carried namespaces (the warm discount -02 removed), and moq5 closes the session on an update that changes the first HOP_PATH entry.

# Relationship to moq-lite

The cluster draft started as the moq-transport form of the hop and route-cost model in [[moq-lite]]. moq-lite-06 used Hop ID lists aligned with this draft. moq-lite-07 replaced them with its own path-vector routing (Node IDs, ROUTE, DEAD, DRAIN). The cluster extension is now the mechanism for moq-transport sessions only.

# History

- **2026-07-20**: moq-dev routes by cumulative cost on lite-06 announcements ([#2424](https://github.com/moq-dev/moq/pull/2424)). An earlier prototype with a route-cost draft ([#2179](https://github.com/moq-dev/moq/pull/2179)) was closed unmerged.
- **2026-08-04**: -00 posted (10 pages), with [[moq-timestamp|timestamp-01]] and [[moq-hang|hang-02]]. The text came from moq-dev's draft pass [#2607](https://github.com/moq-dev/moq/pull/2607). Route cost was scoped to interchangeable advertisements in [#2613](https://github.com/moq-dev/moq/pull/2613).
- **2026-08-05**: moq-dev implements the extension over moq-transport ([#2629](https://github.com/moq-dev/moq/pull/2629), +2662/−408). A LAN peer mesh over mDNS followed on 2026-08-06 ([#2585](https://github.com/moq-dev/moq/pull/2585)).
- **2026-09-21**: -01 posted (14 pages).
- **2026-12-08**: -02 posted (13 pages), one of 12 Curley drafts posted that evening. See [[moq-lite]].

# Links

- **Datatracker**: https://datatracker.ietf.org/doc/draft-lcurley-moq-cluster/
- **-02 text**: https://www.ietf.org/archive/id/draft-lcurley-moq-cluster-02.txt
- **Source**: `drafts/draft-lcurley-moq-cluster.md` in [moq-dev/moq](https://github.com/moq-dev/moq)

# Related
- [[moq-transport]] — the protocol this extension clusters
- [[moq-lite]] — Curley's simplified protocol, which now has native routing
- [[moq-solicit]] — sibling extension controlling unsolicited PUBLISH_NAMESPACE
- [[moq-hidden]] — sibling extension hiding `.`-prefixed namespaces from discovery
- [[moq-redundant-publishers]] — another individual draft on redundant publishers
- [[moq-dev]] — implementation
- [[openmoq]] — moqx and moq5 implementations
- [[luke-curley]] — author
- [[relays]] — relay and CDN architecture
