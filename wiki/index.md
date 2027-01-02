---
title: "MOQ Wiki Index"
tags: [index, navigation]
date: 2026-04-14
last_updated: 2027-01-02
status: current
---

A living knowledge base tracking the **Media over QUIC** protocol ecosystem.
Updated daily by an LLM from Slack, GitHub, IETF mailing list, and datatracker.

> **Suggest content or corrections**: [File an issue](https://github.com/tobbee/moq-llm-wiki/issues/new) on the wiki repo to request coverage of a topic, implementation, or discussion, or to report corrections. It will be picked up by the next automated update.

# IETF Drafts

| Draft | Version | Status | Summary |
|-------|---------|--------|---------|
| [[moq-transport]] | draft-23 | Active (**-23 2026-11-02**) | Core publish/subscribe transport protocol over QUIC/WebTransport. **-23 published 2026-11-02 at the IETF 127 deadline** (PAUSED, Gone state, count-encoded FILL_PARAMETERS, Error Details/REDIRECT); draft-18 + draft-22 remain the interop targets. Earlier: (-22 published 2026-10-01 — the Seattle interop target with -18; one wire change vs -20/21: Location Filter Type) |
| [[moq-msf]] | draft-02 | Active (**-02 posted 2026-11-15**, 100 pages) | MOQT Streaming Format - media delivery over MOQT. **-02 adds a Security Considerations section, transport-23 terminology alignment, a LOC→MOQT `streamMapping`, Multi-Variant Fast Track Switching, catalog-references-catalog + an `update` delta, and new IANA (MSF Parameters registry + `MSF_COMPRESSION` 0x78)** (-01 published 2026-06-02) |
| [[moq-loc]] | draft-05 | Active (**-05 2026-11-02**) | Adds a `CODEC_STRING` property (0x11). Low Overhead Media Container for interactive streaming (adds audio config; -04 fixes the shared IANA registry values) |
| [[moq-secure-objects]] | draft-01 | Active (**-01 2026-07-06**) | End-to-end authenticated encryption for MOQT objects (adds test vectors) |
| [[moq-privacy-pass]] | draft-04 | Active (**-04 2026-11-02**) | Rebuilt on the AUTH design team model (AUTH CHALLENGE/REQUEST/RESPONSE, transport-23 alignment). Privacy-preserving authentication via Privacy Pass tokens (major MoQT-integration rebuild) |
| [[moq-c4m]] | draft-02 | Active (**-02 2026-11-02**) | DPoP folded in (`ckt`), `moqt` claim versioning, connection-scoped replay. Authorization via CTA WAVE Common Access Tokens (CAT/CWT) — scoped bearer-token auth for MOQT |
| [[moq-cmsf]] | draft-02 | Active | CMAF-compliant extension of MSF. **-02 published 2026-12-16**: aligned with MSF -02, MoQT -23 and LOC -05; stream mapping, `initRef` required, SAP-type timeline, emsg field, CENC with object encryption; [[moqtail]]'s player follows -02 the same day |
| [[moq-moqpack]] | draft-00 | Individual | QPACK compression for MOQT control messages |
| [[moq-media-interop]] | draft-03 | Individual — **EXPIRED 2026-04-23**, no -04 | Media wire format over LOC for H.264/Opus/AAC ([[jordi-cenzano\|Jordi Cenzano]]); LOC media interop now relies on what is already implemented |
| [[moq-e2ee]] | draft-01 | Individual (**-01 2026-12-08**) | MoQ End-to-End Encryption Profile (`moq-e2ee-01`) — shared broadcast secret; -01 binds the broadcast name into all names and keys, keys per Group, reversible AES-GCM track names, the publisher's route Identity instead of epochs ([[luke-curley\|Luke Curley]]) |
| [[moq-solicit]] | draft-01 | Individual (**-01 2026-12-08**) | MoQ Solicit Extension — a `SOLICIT` setup option asking the peer not to send unsolicited `PUBLISH_NAMESPACE`; -01 drops enforcement (an unsolicited one is just processed) and merges duplicate advertisements ([[luke-curley\|Luke Curley]]) |
| [[moq-flate]] | draft-01 | Individual (**-01 2026-12-08**) | DEFLATE Compressed Tracks for MoQ — one raw DEFLATE stream per subgroup; -01 adds transport signalling (moq-lite-07 TRACK_INFO; MOQT FLATE Setup Option + COMPRESSION/INFLATED_SIZE properties) and relay inflation for peers without it ([[luke-curley\|Luke Curley]]) |
| [[moq-mpegts]] | draft-01 | Individual (**-01 2026-12-08**) | MoQ MPEG-TS Catalog Extension — `mpegts` catalog section keeping PIDs, PMT descriptors and SI through demux; -01 adds whole-packet passthrough (also listed as an MSFTS `mpeg2ts` track), `pesPacket`, PCR-derived timing and SCTE-35 rewrite ([[luke-curley\|Luke Curley]]) |
| [[moq-lite]] | draft-07 | Individual (**-07 2026-12-08**, 47 pp) | Simplified transport protocol by Luke Curley. -07 names Groups by timestamp, drops FETCH for multi-Range SUBSCRIBE, splits drops into DROP/SKIP/OLD, adds hidden paths, an auth stream and relay path-vector routing; the moq-dev default since 0.22.0 |
| [[moq-cluster]] | draft-02 | Individual (**-02 2026-12-08**) | MoQ Cluster Extension — relay-mesh Hop-ID path vector + accumulated route cost; -02 removes the "warm discount", treats a namespace as one broadcast for failover, keeps PUBLISH out of the mesh; implemented in moq-dev, moqx and moq5 ([[luke-curley\|Luke Curley]]) |
| [[moq-hang]] | draft-04 | Individual (**-04 2026-12-08**, 29 pp) | Media over QUIC - Hang — now "the media format built on top of moq-lite": catalog `sync` section, audio `lang`, colour/HDR fields, `cts` container for B-frames, `cea608` captions and `transcript` tracks, HLS/DASH segment grid; Recording and MPEG-TS SI sections removed ([[luke-curley\|Luke Curley]]) |
| [[moq-hidden]] | draft-00 | Individual (**NEW 2026-12-08**) | MoQ Hidden Extension — namespaces with a `.`-led field stay out of SUBSCRIBE_NAMESPACE / PUBLISH_NAMESPACE discovery unless the subscriber opts in (HIDDEN Setup Option + parameter); moq-lite-07 has the same rule built in ([[luke-curley\|Luke Curley]]) |
| [[moq-socket]] | draft-00 | Individual (**NEW 2026-12-08**) | Client/Server Sockets over MoQ — point-to-point sessions, incl. a TCP-like `stream` protocol, from paired tracks under hidden `.server`/`.client` namespaces; no wire extension; moq-dev removed its socket code in Nov ([[luke-curley\|Luke Curley]]) |
| [[moq-namespace-count]] | draft-00 | Individual (**NEW 2026-12-08**) | MoQ Namespace Count Extension — a count on SUBSCRIBE_NAMESPACE's REQUEST_OK so subscribers know when the initial NAMESPACE set is complete; was `active-count` in moq-dev ([[luke-curley\|Luke Curley]]) |
| [[moq-timestamp]] | draft-02 | Individual (**-02 2026-12-08**) | MoQ ID Timestamps — decode time carried in Group and Object IDs (`ID_TIMESCALE` 0x40B70, `TIMESTAMP_TIE` 0x40B72), no per-object bytes when timestamps increase; used by moq-dev on every moq-transport draft ([[luke-curley\|Luke Curley]]) |
| [[moq-timestamp-properties]] | draft-01 | Individual (**-01 2026-11-02**) | Timestamp Properties for MOQT — a richer, property-only timestamp set (TIMESCALE/CLOCK_ID/TIMESTAMP_ORIGIN/TIMESTAMP_MAPPING track props + OBJECT_TIMESTAMP) with origin/delta compression; Oct-6 list discussion framed it as the **foundational property layer** others (incl. [[moq-tempo]], [[moq-end-to-end-delivery-timeout]]) build on, alongside [[moq-timestamp]] ([[alan-frindell\|Alan Frindell]] + [[ian-swett\|Ian Swett]]) |
| [[moq-end-to-end-delivery-timeout]] | draft-00 | Individual (**NEW 2026-10-06**) | End-to-End Delivery Timeouts for MOQT — a source-anchored object deadline (setup option + END_TO_END_OBJECT_DELIVERY_TIMEOUT parameter) so total age is bounded across relays instead of resetting each hop; builds on the timestamp drafts ([[aman-sharma\|Aman Sharma]]) |
| [[moq-subscription-flow-control]] | draft-00 | Individual (**NEW 2026-10-07**) | Subscription Flow Control Extension for MOQT — subscription-level flow control (SUBSCRIPTION_FLOW_CONTROL setup option, MAX_SUB_STREAMS/MAX_SUB_BYTES limits, SUB_FLOW_CONTROL_UPDATE credit grants, SUB_STREAMS_BLOCKED/SUB_BYTES_BLOCKED signals) bounding total streams/bytes per subscription beyond QUIC's per-stream/per-session flow control ([[alan-frindell\|Alan Frindell]] + [[ian-swett\|Ian Swett]]) |
| [[moq-probing]] | draft-00 | Individual (**NEW 2026-10-12**) | Probe Tracks for Bandwidth Estimation in MoQ — synthetic, session-scoped, non-forwarded **probe tracks** (downlink via `(.session,.probe)` SUBSCRIBE, uplink via `(.session,.sink)`) that measure a single hop's available bandwidth beyond the current media bitrate, with paced/greedy "shapes" encoded in the track name; a building block for [[switch-abr\|ABR]] step-up decisions ([[zafer-gurel\|Zafer Gürel]] + [[ali-begen\|Ali C. Begen]] + Deniz Ugur, [[moqtail]]) |
| [[moq-fast-switching]] | draft-01 | Individual (**-01 2026-11-15**) | Subscriber-Side Multi-Variant Fast Track Switching for MOQT — a subscriber switches between tracks at the *same* bitrate but *different* keyframe (GoP) intervals, kept in a per-bitrate "GoP Ladder" with aligned Group IDs advertised via the MSF `keyframeSpacing`/`altGroup` catalog fields; the subscriber computes the earliest cross-track switch point and executes it via [[switch-abr\|SWITCH_FROM]] soft-mode. **-01 (posted with [[moq-msf|msf-02]]) reframes it as the subscriber-side consumer of MSF-02's Multi-Variant Fast Track Switching**, superseding the MSF "zapping" proposal (Deniz Ugur + [[zafer-gurel\|Zafer Gürel]] + [[ali-begen\|Ali C. Begen]], [[moqtail]]) |
| [[moq-object-acks]] | draft-00 | Individual (**NEW 2026-11-02**) | MOQT Object Acknowledgements ([[victor-vasiliev\|Vasiliev]]): the subscriber ACKs each processed object with a signed delta from an application deadline, as a publisher-side ABR signal; already implemented in Google's quiche moqt |
| [[moq-content-stitching]] | draft-00 | Individual (**NEW 2026-11-02**) | Content Stitching ([[mike-english\|English]]): composed tracks built from shared ingredient tracks, so personalised variants and ad substitution don't multiply cache cost; vocabulary-only for now |
| [[moq-test-tracks]] | draft-00 | Individual (**NEW 2026-11-02**) | MOQT Media Test Tracks ([[giovanni-marzot\|Marzot]]): `mtt_00` namespaces encode content, packaging (LOC/CMAF/LOCMAF), codecs, resolution, catalog and init-data placement so any publisher can generate media of a known shape for interop testing |
| [[moq-relay-dos]] | draft-02 | Individual (**-02 2026-11-03**) | Denial-of-Service Considerations for MoQ Relay Deployments ([[mike-english\|English]]): threat model, control/data-plane costs, and a table of the protocol limits relay defences rely on; IETF 127 slot requested |
| [[moq-nmsf]] | draft-01 | Individual | Neural Video Codec Packaging for MSF |
| [[moq-msfts]] | draft-02 | Individual (**-02 2026-10-14**) | MPEG-2 Transport Stream Packaging for MSF (`m2ts`) — second revision in three weeks (Gregoire/Red5 + [[gwendal-simon\|Simon]]/Quortex); note the adjacent [[moq-mpegts]] and the new MMT path [[moq-mmt]] |
| [[moq-mmt]] | draft-03 | Individual (**-03 2026-11-20**) | MPEG Media Transport (MMT) Packaging for Media over QUIC — maps MMTP packets → MoQ Objects, MPU boundaries → Groups, with S-TSID↔catalog conversion to bridge ATSC 3.0 / ARIB STD-B60 broadcast without transcoding; **-03 revised post-IETF 127** (Omar Ramadan, Blockcast) |
| [[moq-fec]] | draft-01 → split | Individual (**spinouts → -01 2026-11-20**: fec-core / fec-block-codes / fec-catalog / fec-multicast; base fec-01 2026-10-28) | Forward Error Correction for Media over QUIC — catalog-signaled repair tracks + repair-object formats; **RaptorQ (RFC 6330)** MTI with an algorithm registry, ISO/IEC 23008-1 (MMT) block profile, ATSC 3.0 / ARIB STD-B60 compatible; the core/block-codes/catalog/multicast split revised to **-01 post-IETF 127** (Omar Ramadan, Blockcast) |
| [[moq-multicast]] | draft-03 | Individual (**-03 2026-11-20**) | Multicast Delivery and Endpoint Discovery for MoQ — MMTP packets uniformly over native SSM / AMT / broadcast, catalog-based endpoint discovery, `bc-provenance` per-group signed-digest auth securing an integrity-unprotected UDP multicast channel; **-03 revised post-IETF 127** (Omar Ramadan, Blockcast) |
| [[moq-locmaf]] | draft-02 | Individual (**-02 2026-12-01**, packaging version 0.4; adoption paused after IETF 127; Dec-11 chair proposal: a WG design team with MPEG experts, led by Einarsson; its list `moq-locmaf-dt` opened Dec-17) | Low Overhead CMAF for Media over QUIC — [[tobbe-einarsson|Torbjörn Einarsson]] + Hugo Björs; -02 aligns with MSF -02 and adds `mfhd` sequence numbers, [Eyevinn/locmaf](https://github.com/Eyevinn/locmaf) ref impl |
| [[moq-redundant-publishers]] | draft-00 | Individual (**NEW 2026-12-03**) | Redundant Publishers for MoQ — a `REDUNDANT_PUBLISHERS` Mandatory Track Property so redundant encoders can publish one Track; relays deliver each Group from one Original Publisher and truncate on failure ([[gwendal-simon\|Simon]]/Quortex + [[steven-riedl\|Riedl]]/Paramount) |
| [[moq-mlm-token-streams]] | draft-00 | Individual (**NEW 2026-12-04**) | MOQT Mapping for Token Streams of Multimodal AI — discrete tokens and continuous embeddings as tracks/groups/objects, one AI Data Unit per Object, importance-driven priority, datagrams vs subgroup streams; Rufael Mekuria (Huawei) |
| [[moq-live-agent-interaction]] | draft-02 | Individual (**-02 2026-09-28**) | Live Agent Interaction over MoQ — real-time AI-agent/voice profile (turns→Groups, tokens→Objects; -02 adds per-action tool authorization); Yanmei Liu + Dapeng Liu (Alibaba) |
| [[moq-feedback]] | draft-03 | Individual (**-03 2026-11-18**) | MoQ Feedback — receiver→sender delivery-quality reports via a per-Object "Feedback Track" (Multimodal Feedback/MMF); Yanmei Liu + Minghui Jiang (Alibaba) + Ronghua Wu (Ant Group) |
| [[moq-mocha]] | draft-00 (×6) | Individual (**NEW 2026-07-06**) | MOCHA — "MoQ Open Communication & Hosting Architecture": a 6-part RTC suite (chat, meetings, identity, MLS keying, reactions, address book) over MoQT; Cullen Jennings + Suhas Nandakumar (Cisco) |
| [[moq-tempo]] | draft-00 | Individual (**NEW 2026-07-06**) | TEMPO — synchronized media playout orchestration (publisher/relay timestamps + PlaySyncServer feedback); Suhas Nandakumar + Cullen Jennings (Cisco) |
| [[moq-conditional-filtering]] | draft-01 | Individual (**-01 2026-09-14**) | Conditional Range Filters for MOQT — `RANGE_FILTER_CONDITION` lets a relay activate/deactivate filter sets autonomously on real-time metrics (no `REQUEST_UPDATE`), plus `PRIOR_SUBGROUP_ID_GAP` to distinguish shedding from loss; [[yu-you\|Yu You]] (Nokia). -01 renamed `draft-yuyou-conditional-filtering` → `draft-yuyou-moq-conditional-filtering` |
| [[moq-discovery]] | moq-uri-01 | **WG-adopted 2026-12-07** (-01 2026-11-02; no `draft-ietf-moq-uri-00` yet) | **MOQT URI and Discovery** — `draft-jennings-moq-discovery` **replaced by `draft-jennings-moq-uri-00`** (Oct-7, 14 pp, Standards Track): now defines the `moqt` URI scheme + resolution + X.509 (SAN-only) cert matching **alongside** SVCB/HTTPS + SRV + DNS-SD/mDNS discovery — the external home for the URI definition transport #1971 moves out of scope; co-chair [[magnus-westerlund|Magnus Westerlund]] opened a **WG adoption call** on-list Nov-20 after IETF 127. Cullen Jennings + Suhas Nandakumar (Cisco) |
| [[moq-overview]] | draft-02 | Individual (**-02 2026-11-02; authors request WG adoption**) | Media over QUIC Overview — Informational suite survey; co-chair Magnus Westerlund (Ericsson) + Zaheduzzaman Sarker (Nokia) |
| [[compressed-mp4]] | draft-00 | Individual | Varint compression scheme for ISO BMFF / fMP4 (96 → ~21 bytes per fragment) |

For a complete list of all 24+ related individual Internet-Drafts, see the [IETF Datatracker MOQ documents page](https://datatracker.ietf.org/group/moq/documents/). Notable individual drafts not yet covered in the wiki include: draft-duke-moq-subscribe-rewind-02 (Rewind subscription filter), draft-pardue-moq-qlog-moq-events-08 (qlog event definitions, **-08 2026-09-17**), draft-englishm-moq-cdn-provisioning-00 (CDN provisioning), draft-englishm-moq-relay-dos-01 (relay DoS considerations, **-01 2026-07-06**), draft-altanai-moq-relay-geocode-01 (geographic location for MoQ relays, **-01 2026-07-24**), the three [[moq-msf|MSF]] event-timeline spinout drafts by Will Law + Suhas Nandakumar (all **-00 2026-07-06**): draft-wilaw-moq-scte35-event-timeline-00, draft-wilaw-moq-webvtt-msf-00, and draft-law-moq-imsc1-msf-00, draft-riedl-moq-ad-creative-signaling-02 (**-02 2026-11-20**, "Ad Creative Signaling over the MSF Event Timeline", [[steven-riedl|Steven Riedl]]), and two individual drafts by [[aman-sharma|Aman Sharma]] (U. Michigan): draft-sharma-moq-atomic-subscription-bundles-00 (**NEW 2026-09-15**, "Atomic Subscription Bundles for MoQ Transport", formalizing moq-transport issue #1860) and draft-sharma-moq-cache-signaling-00 (**NEW 2026-09-15**, "Cache Signaling for MoQ Transport", formalizing issue #1907). **Posted 2026-11-15**: draft-yuyou-moq-v3c-01 ("Transport of V3C Bitstreams over MOQT" — a new `v3c` [[moq-msf|MSF]] packaging type for volumetric/immersive media; [[yu-you|Yu You]] + four Nokia co-authors) and draft-altanai-moq-ai-subscriber-advantage-00 ("Detecting AI-Driven Subscriber Advantage in MoQ" — informational, resource-budget detection at shared relays; Altanai Bisht, Cisco). **New post-IETF 127 (2026-11-17→20)**: draft-nandakumar-moq-e2e-session-tests-00 (**2026-11-17**, "End-to-End Session Tests for Media over QUIC Transport" — a harness of named end-to-end session test scenarios, Suhas Nandakumar; the runner side lands as interop PRs #205/#206's `ts-*` cases), draft-evens-moq-fabric-00 (**2026-11-18**, "MoQ Fabric", Tim Evens), and draft-altanai-moq-relay-diagnostics-00 (**2026-11-20**, relay diagnostics; Altanai Bisht), draft-sharma-moq-trace-context-00/-01 (**2026-11-25**, -01 **2026-12-16** adds session tracing in SETUP and per-Object tracing; W3C Trace Context on SUBSCRIBE/FETCH so tools can follow a request across relays). Cullen Jennings also floated draft-vvv-moqt-object-acks on-list (Nov-18).

# Protocol Concepts

- [[publish-subscribe]] - Core pub/sub model and message flow
- [[relays]] - Relay architecture and CDN integration
- [[subgroups-and-objects]] - Data model: tracks, groups, subgroups, objects (+ wire-format diff 14/16/17)
- [[streams-and-framing]] - Stream classes and code points across drafts 14/16/17
- [[joining-fetch]] - Joining a live stream mid-session: **fill fetch** and `FILL_PARAMETERS` (shipped draft-20, replacing Joining FETCH)
- [[qmux]] - QUIC multiplexing over TCP for fallback transport; also covers `draft-lcurley-qmux-websocket` (QMux over WebSocket, **-01 2026-12-08**)
- [[track-properties]] - Object and track metadata system (Extensions → Properties rename)

# Design Debates

- [[switch-abr]] - Client-side ABR switching (resolved June 2026 as the SWITCH_FROM parameter; SSTS rewrite on SWITCH_FROM proposed Dec-16)
- [[joining-fetch-dissent]] - Competing proposals for joining live streams (resolved June 2026: fill fetch + Range Filters)
- [[open-issues-analysis]] - Full evaluation of all open issues (April 2026)

# Media & Streaming

- [[media-packaging]] - LOC vs CMAF container approaches
- [[adaptive-bitrate]] - ABR switching in MOQ
- [[catalog-format]] - Track catalog and delta updates

# Implementations

See **[[overview|Implementations Overview]]** for the full comparison — language, draft versions, roles (Pub/Sub/Relay/Player), and media/feature support.

- [[moq-dev]] - Luke Curley's Rust+TypeScript monorepo (moq-lite + Hang player)
- [[moq-rs]] - Cloudflare's IETF-aligned Rust implementation (cloudflare/moq-rs)
- [[moq-js]] - IETF-aligned JavaScript/browser library (video-dev/moq-js)
- [[moxygen]] - Meta's C++ relay (mvfst-based)
- [[libquicr]] - Cisco's C++ library with Go bindings
- [[aiomoqt]] - Python async implementation
- [[xquic-moq]] - Alibaba's XQUIC-based implementation
- [[moqlivemock]] - Eyevinn's Go transport + JS CMSF player + `mlmrel` relay (draft-18, DRM; tuple namespaces + pull discovery since v0.15.0)
- [[moqtail]] - Publisher, subscriber, and relay with LOC, CMSF and LOCMAF demos ([[zafer-gurel\|Zafer Gürel]]; draft-22 relay in the runner, draft-20/22 FETCH wire since Oct-13; relay@0.20.0 on Dec-18 with CMSF -02 and an SSTS Backpressure controller)
- [[imquic]] - Meetecho's C library, also supports RoQ ([[lorenzo-miniero]]; draft-16 through draft-19, -19 merged to `main` July 19)
- [[quiche-moq]] - Google's C++ MoQT in Chromium's QUICHE library (draft-22 on `main` since Nov-16; Joining FETCH removed Dec-16)
- [[shaka-player]] - Google's production browser player on MoQ; **drafts 18 · 20 · 21 on `main`**, CMSF + LOC + **LOCMAF** + m2ts packagings, multi-DRM (experimental build only; released builds still at draft-16)
- [[openmoq]] - Industry consortium (Akamai, Cisco, RED5, YouTube, etc.); moqx relay ([openmoq/moqx](https://github.com/openmoq/moqx), v0.3.9, drafts 16/18/22) built on its moxygen fork
- [[moqintosh]] - Pure-Swift iOS client by gazzy / Toshiro Igarashi (draft-14, client-only)
- [[mediamtx|MediaMTX]] - Go multi-protocol media server with a native MoQ server; **drafts 16–19**, the widest range in the ecosystem (~19.9k stars, not yet in the interop runner)
- [[moq-go]] - Go session library + relay by Vsevolod Strukchinsky; **draft-19** — the interop runner's original "ahead of target" endpoint (Pluto TV / Paramount's `stitcher-moq` declared **draft-20** on Sep-11, the first draft-20 endpoint)
- [[laps|LAPS]] - Cisco's MOQT relay with Edge/Via/Stub relay-mesh peering, on [[libquicr]]
- [[moqtransport]] - The Go MoQ Transport library ([[mathis-engelbart|Mathis Engelbart]]) and Eyevinn's downstream fork
- [[warp-player]] - Eyevinn's TypeScript CMSF player using MSE playback
- **Moqtopus** - C++/MsQuic client for Unreal Engine by [[kota-yatagai|Kota Yatagai]] ([kota-yata/Moqtopus](https://github.com/kota-yata/Moqtopus), announced June 4 2026; draft-18, running at-target in the interop runner)
- **MOQ5** - Red5 Pro's sans-I/O C protocol core (draft-16/18), interop-registered; see [[openmoq]]
- **Playa** - Red5 Pro's TypeScript player suite, npm `@moqt/*` + `@playa/player` v0.5.7; see [[openmoq]]

## Draft Version Support Summary

Moved to the dedicated **[[overview|Implementations Overview]]** page (language, draft versions, roles, and media/feature support in one table).

# People & Organizations

- [[alan-frindell]] - Meta, editor of moq-transport
- [[ian-swett]] - Google, editor of moq-transport
- [[suhas-nandakumar]] - Cisco, author of moq-transport, secure-objects, LOC
- [[victor-vasiliev]] - Google, author of moq-transport, quiche-moq developer
- [[luke-curley]] - moq-rs creator, active implementer
- [[will-law]] - Akamai, editor of MSF/CMSF
- [[mike-english]] - Cloudflare, maintainer of moq-rs/moq-js, interop runner
- [[lorenzo-miniero]] - Meetecho, Janus-based implementation
- [[martin-duke]] - **MOQ WG co-chair**; rewind proposal, quiche-moq developer
- [[magnus-westerlund]] - Ericsson, **MOQ WG co-chair**, co-author of [[moq-overview]]
- [[zaheduzzaman-sarker]] - Nokia, **MOQ WG co-chair**, co-author of [[moq-overview]] and [[moq-conditional-filtering]]
- [[cullen-jennings]] - Cisco, author of [[moq-mocha|MOCHA]], [[moq-discovery]], [[moq-tempo|TEMPO]]
- [[mo-zanaty]] - Cisco, filter design lead (Range/Location/Top Tracks)
- [[yu-you]] - Nokia, relay implementer, corresponding author of [[moq-conditional-filtering]]
- [[ali-begen]] - Networked Media, streaming researcher, [[moqtail]] contributor
- [[mathis-engelbart]] - TUM, author of the Go [[moqtransport]] library
- [[lucas-pardue]] - Cloudflare, author of the MoQ qlog/mlog event definitions
- [[gwendal-simon]] - Synamedia, SWITCH/SSTS co-driver, [[moq-msfts|MSFTS]] author
- [[zafer-gurel]] - Ozyegin/Networked Media, [[moqtail]] maintainer
- [[giovanni-marzot]] - [[openmoq|OpenMOQ]], author of [[aiomoqt]]
- [[jordi-cenzano]] - Meta, moq-encoder-player, [[moq-media-interop]]
- [[mondain|Paul Gregoire (mondain)]] - Red5 Pro / OpenMOQ implementer
- [[kota-yatagai]] - Keio University, author of Moqtopus (Unreal Engine)
- [[steven-riedl]] - Pluto TV/Paramount, SSAI operator perspective on interop
- [[aman-sharma]] - University of Michigan, [[moq-transport]] editor, [[moqtail]] contributor and interop bug-finder
- [[michal-hosna|Michal Hošna]] - CDN77 (Prague), [[moq-transport]] Properties/Publisher-Priority design, CAT4MOQ auth
- [[martin-thomson]] - Mozilla, transport/security review
- [[tobbe-einarsson|Torbjörn Einarsson]] - Eyevinn, co-author of LOCMAF, author of moqlivemock/warp-player, wiki maintainer

# Active Discussions

- [[discussions-2027-01]] - January 2027 discussions (moq-lite-08 drops FETCH; Cloudflare's hosted draft-18 relay refuses publishers; moqtail load-test PRs; runner fix for TSDuck's notice)
- [[discussions-2026-12]] - December 2026 discussions (LOCMAF -02; moq-operations repo; Mandatory Track Properties kept with editorial fixes; auth expiry and spawned subscriptions; Object Flags merged; redundant-publishers draft; AI token-streams draft; MSF timeline paging; moq-lite-07 default; moq-wasm joins interop; twelve Curley drafts incl. moq-lite-07 and hang-04; moq-dev 0.22.0; moq-uri adopted; CMSF aligns with MSF -02; fill-fetch and SWITCH_FROM review; one CMAF header per track; LOCMAF design-team proposal; draft-20 call closed and -21 call opened; Dec-14 interim agenda; quiche-moq remote endpoint down; Einarsson's LOCMAF design-team plan; first outside PRs to quiche_moq; interim-32: SWITCH_FROM narrowed to Group alignment, FilterSets folded into two parameters (#2090), Subgroup Properties poll; CMSF -02, followed by moqtail the same day; shared Track Alias folded into #1875; quiche drops Joining FETCH; SSTS on SWITCH_FROM; one fill fetch at a time (#2069); LOCMAF design-team list; moqt-nr back in interop; INVALID_RANGE and the datagram delivery timeout merged; #2003 closed for redundant publishers; IANA registry cleanup (#2096); WebTransport drain as an implied GOAWAY (#2097); secure-objects Key ID collides with OBJECT_DELIVERY_TIMEOUT; moqtransport GOAWAY; moq-dev removes E2EE; moq-dev opens 0.23 with a redesigned moq-lite-08)
- [[discussions-2026-11]] - November 2026 discussions (draft-23 published at the IETF 127 deadline with ~20 individual drafts; draft-22 adoption wave; moq-rs main → draft-18; IETF 127 agenda requests)
- [[discussions-2026-10]] - October 2026 discussions (draft-22; Seattle interim run-up)
- [[discussions-2026-09]] - September 2026 discussions
- [[discussions-2026-08]] - August 2026 discussions
- [[discussions-2026-07]] - July 2026 discussions
- [[discussions-2026-06]] - June 2026 discussions
- [[discussions-2026-05]] - May 2026 discussions
- [[discussions-2026-04]] - April 2026 discussions
- [[discussions-2026-03]] - March 2026 discussions (IETF 125 Shenzhen)
- [[discussions-2026-02]] - February 2026 discussions (Boulder Interim + Hackathon)
- [[discussions-2026-01]] - January 2026 discussions (draft-16 release)

# Meetings

- [[interim-meetings]] - Interim meeting schedule and links to notes/recordings

# Interop

- [[interop-runner]] - Standardized cross-implementation test framework
- [[interop-status]] - Interop orientation: the target draft, known cross-impl issues, live-vs-automated testing
- [[interop-endpoints]] - Public relay endpoints for testing

# Community Resources

- **[IETF Datatracker — MOQ WG](https://datatracker.ietf.org/group/moq/documents/)** — Canonical list of all WG and related individual drafts
- **[[moq-monthly|MoQ Monthly]]** ([buttondown](https://buttondown.com/moqmonthly)) — Periodic newsletter by [[mike-english|Mike English]]; **dormant since issue #2 (2026-05-31)**
- **[deMOQed 2026](https://moqalliance.org/demoqed-2026/)** — the first dedicated MoQ conference, **Oct 8 2026, 1–8pm at the Alamo Drafthouse, San Francisco** (SF Tech Week); hosted by the **MoQ Alliance** (implementer companies incl. Cloudflare, Mux, OpenMOQ), practical-applications focus, $99 entry (no sponsors). Announced by [[luke-curley|Luke Curley]] Aug-28 ([moq.dev/blog/demoqed](https://moq.dev/blog/demoqed/))
- **[Demuxed MoQ Talks](https://www.youtube.com/playlist?list=PLiF9acz7G1ppuCCYHjke1p-GSpWNJOdOl)** — Curated playlist of MoQ-related conference talks
- **[Montevideo Tech Summer Camp](https://montevideotech.dev/summer-camp-2026-moq-project/)** — Annual open-source collaboration event with MoQ projects ([2025](https://montevideotech.dev/summercamp2025/), [2026](https://montevideotech.dev/summer-camp-2026-moq-project/))
- **[moq.dev Discord](https://discord.gg/FCYF3p99mr)** — Community chat for MoQ developers, run by Luke Curley
- **[Mailing List Archive](https://mailarchive.ietf.org/arch/browse/moq/)** — moq@ietf.org IETF mailing list
- **[Slack #moq](https://quicdev.slack.com/)** — Primary developer chat in quicdev workspace
