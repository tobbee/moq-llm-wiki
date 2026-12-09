---
title: "Luke Curley"
tags: [person, implementer]
date: 2026-04-13
last_updated: 2026-12-09
status: current
---

**Slack**: @Luke Curley (U046XL3642Y)
**Role**: Creator of [[moq-dev]] (moq-dev/moq), active implementer, interop testing leader

# Contributions

- Creator of the original moq-rs (now [[moq-dev]]), which also spawned [[moq-rs]] (Cloudflare) and [[moq-js]] (video-dev) as sibling forks
- Author of a family of individual drafts that follow the [[moq-dev]] code. On **2026-12-08** he posted twelve at once, after aligning the text with the 0.22.0 release:
  - [[moq-lite|draft-lcurley-moq-lite-07]]: the simplified transport protocol (-05 2026-06-30, -06 2026-09-24, -07 2026-12-08); lite-07 is the moq-dev default
  - [[moq-hang|draft-lcurley-moq-hang-04]]: media catalog and container layer on moq-lite
  - [[moq-timestamp|draft-lcurley-moq-timestamp-02]]: timescale and timestamps for MoQ Objects (-00 2026-06-12, -01 2026-08-04)
  - [[moq-cluster|draft-lcurley-moq-cluster-02]], [[moq-solicit|draft-lcurley-moq-solicit-01]], [[moq-e2ee|draft-lcurley-moq-e2ee-01]], [[moq-flate|draft-lcurley-moq-flate-01]], [[moq-mpegts|draft-lcurley-moq-mpegts-01]]
  - [[qmux|draft-lcurley-qmux-websocket-01]]: QMux over WebSocket (-00 2026-08-03)
  - new: [[moq-hidden|draft-lcurley-moq-hidden-00]], [[moq-socket|draft-lcurley-moq-socket-00]], [[moq-namespace-count|draft-lcurley-moq-namespace-count-00]]
- Runs public interop infrastructure at `cdn.moq.dev`
- Author of [[compressed-mp4|draft-lcurley-compressed-mp4-00]] — varint compression scheme for ISO BMFF reducing per-fragment overhead from ~96 to ~21 bytes
- Created the qmux library for TCP fallback
- Maintains interop documentation at [doc.moq.dev](https://doc.moq.dev/concept/standard/interop.html)

# Recent Activity (March-April 2026)

- Released initial draft-17 and [[qmux]] support (2026-03-17) - generated 74 replies in Slack
- Proposed CMAF compression as bridge between LOC and CMAF (2026-03-18)
- Achieved v17 interop with [[lorenzo-miniero]]'s implementation (2026-04-01)
- Active in ALPN negotiation design for qmux versioning
- Clarified PUBLISH_NAMESPACE vs SUBSCRIBE_NAMESPACE behavior for generic libraries (2026-03-23)
- Published **MoQ Boy** demo (2026-04-17) — Game Boy emulator streaming via MOQT at moq.dev/blog/moq-boy/. Highlights SUBSCRIBE_NAMESPACE as "extremely powerful"; encoding pauses with no active subscriber; player auto-manages subscriptions by visibility/audio state.
