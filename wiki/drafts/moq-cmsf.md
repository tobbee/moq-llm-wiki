---
title: "CMSF - CMAF Compliant MOQT Streaming Format"
tags: [draft, media, cmaf, streaming-format]
date: 2026-04-10
last_updated: 2026-12-21
status: current
draft_version: "02"
ietf_url: "https://datatracker.ietf.org/doc/draft-ietf-moq-cmsf/"
---

**draft-ietf-moq-cmsf-02** | 38 pages | Submitted 2026-12-16 | [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-cmsf/02/)

# Authors
- [[will-law]] (Akamai)

# Abstract

CMSF extends [[moq-msf]] by introducing CMAF-packaged media support. It describes the syntax and semantics for adding CMAF-packaged media to MSF, enabling delivery of CMAF and LOC-compliant content over [[moq-transport]] while maintaining all existing MSF capabilities.

# Relationship to MSF and LOC

- **[[moq-msf]]** is the base streaming format
- **[[moq-loc]]** is the low-overhead container for interactive use
- **CMSF** adds CMAF packaging for traditional OTT/broadcast workflows
- All three work together: CMSF inherits MSF's catalog, timeline, ABR, and LOC support

# Design Tension

The MOQ ecosystem has two container philosophies:
1. **LOC** - Minimal overhead, WebCodecs-native, optimized for real-time
2. **CMAF** - Industry standard for OTT, broad tooling support, higher overhead

CMSF bridges this by allowing CMAF content to flow through the same MSF infrastructure alongside LOC content. [[luke-curley]]'s [compressed-mp4 proposal](https://www.ietf.org/archive/id/draft-lcurley-compressed-mp4-00.html) is another approach to reduce CMAF overhead.

See [[media-packaging]] for a full comparison.

# History

CMSF originated as **draft-law-moq-carp-00** ("CARP - a CMAF compliant implementation of WARP") submitted by [[will-law]] in November 2025. The draft was adopted by the MOQ working group and published as draft-ietf-moq-cmsf-00 in December 2025. The first revision, **draft-ietf-moq-cmsf-01** — the first since -00 — was submitted to the Datatracker in June 2026. **draft-ietf-moq-cmsf-02** followed on 2026-12-16 (38 pages, up from 19), aligned with MSF -02, MoQT -23 and LOC -05. Raw text: `sources/ietf-drafts/draft-ietf-moq-cmsf-02.txt`.

# ContentProtection Signaling

[PR #18](https://github.com/moq-wg/cmsf/pull/18) (merged Apr 14 by [[will-law]]) added ContentProtection signaling to the CMSF spec. The design, proposed by Torbjörn Einarsson ([[moqlivemock|Eyevinn]]), is roughly based on DASH/DASH-IF content protection signaling:

- Defines `contentProtections` as a top-level array of protection descriptors with `refID`s in the catalog
- Each encrypted track references applicable protections via a `contentProtectionRefIDs` array
- Supports the same attributes as DASH/DASH-IF: Widevine, PlayReady, FairPlay, and ECCP (clear key)
- Addresses [issue #8](https://github.com/moq-wg/cmsf/issues/8)

**Implementations**:
- [[moqlivemock]] — Running implementation with Widevine, PlayReady, and FairPlay at [moqlivemock.demo.osaas.io](https://moqlivemock.demo.osaas.io/warp-player/)
- [[shaka-player]] — [PR #9972](https://github.com/shaka-project/shaka-player/pull/9972) merged Apr 14, adding CMSF contentProtection support
- [[moqtail]] — the player follows **-02** since 2026-12-16, ten hours after submission ([52a29bba](https://github.com/moqtail/moqtail/commit/52a29bba); released in moqtail@0.18.0 on Dec-18). It rejects a `cmaf` track that lacks the §3.7.2 fields (`initRef` on every track; video `codec`, `bitrate`, `framerate`; audio `codec`, `bitrate`, `samplerate`, `channelConfig`), whatever the catalog's `version` says, and plays both `streamMapping` values. The `emsg` catalog field is parsed, but the boxes in the media are not read; no content protection yet.

Key rotation is not yet defined — future work can build on this for live catalogs with new `refID`s.

**Clear Key system ID ([PR #31](https://github.com/moq-wg/cmsf/pull/31), opened Dec-01, merged by Law Dec-07).** CMSF requires the ClearKey `systemID` `1077efec-c0b2-4d02-ace3-3c1e52e2fb4b` and says this follows DASH-IF ECCP. [[tobbe-einarsson|Einarsson]] points out that this UUID is the W3C Common SystemID, a PSSH format any DRM system can use, so a Common SystemID box sent for another DRM reads as ClearKey. The PR switches to the DASH-IF Clear Key ID `e2719d58-a985-b3c9-781a-b030af78d30e` (DASH-IF IOP Part 6), keeps the Common SystemID `pssh` box that W3C Clear Key uses for "cenc" init data, and rests the "cbcs" recommendation on FairPlay supporting only cbcs, since DASH-IF allows either scheme. [[moqlivemock]] v0.20.1 and [[warp-player]] v0.18.1 already use the DASH-IF ID.

# Recent Highlights

Day-by-day WG/PR activity lives in [[log|the wiki log]]; this section keeps only durable milestones.

- **LOCMAF as a `locmaf` packaging — by reference, still pending**: CMSF [PR #27](https://github.com/moq-wg/cmsf/pull/27) (open) registers a third `locmaf` packaging mode (between `cmaf` full-chunk passthrough and `loc` codec-elementary frames) by *normative reference* to the standalone [[moq-locmaf|LOCMAF]] draft rather than folding the format text in — so CMSF now spans `cmaf` / `locmaf` / `loc` while LOCMAF stays a sovereign individual draft. The `locmaf` mode carries tagged fields plus unmodified samples so the receiver reconstructs the same CMAF chunk while dropping steady-state overhead to a couple of bytes. The mode picked up its **second implementation** on 2026-09-17, when [[shaka-player]] merged `locmaf` alongside its existing `cmaf` packaging ([PR #10538](https://github.com/shaka-project/shaka-player/pull/10538)) — so a CMSF catalog can now offer both encodings to the same player. With LOCMAF adoption paused after IETF 127, [PR #30](https://github.com/moq-wg/cmsf/pull/30) (Dec-01) offers #27's reference updates (MSF -02, MoQT -23, LOC -05, catalog `version` `draft-02`) without LOCMAF, so either can be merged. **#30 merged on Dec-07**; #27 stays open. On Dec-18 Einarsson updated #27 for -02: it applies -02's `cmaf` track rules to `locmaf` tracks and cites LOCMAF -02 (version 0.4).
- **draft-02 published (2026-12-16): aligned with MSF -02, MoQT -23 and LOC -05.** [[will-law|Law]] merged [#33](https://github.com/moq-wg/cmsf/pull/33) (+533/−66, closes [#32](https://github.com/moq-wg/cmsf/issues/32)), [#34](https://github.com/moq-wg/cmsf/pull/34) (emsg) and [#35](https://github.com/moq-wg/cmsf/pull/35) (change log) that morning and submitted -02. It lists where CMSF departs from MSF: an Object carries one or more CMAF chunks, and a missing `encryptionScheme` does not mean the track is clear. `initRef` is required on every `cmaf` track; the CMAF header travels `inline` or as a track property, never as an Object property, and stays unchanged for the life of the track. The draft adds the required catalog fields per packaging and role, `streamMapping` in `packagingMetadata` (one Subgroup per Group, `group`, the default; or one per Object, `object`), rules for multi-variant track switching, and a SAP-type timeline (T_SAP for SAP types 1–3, earliest presentation time for type 0, in whole milliseconds) with an IANA request for the `org.ietf.moq.cmsf.sap` event timeline type. Content protection ties `contentProtectionRefIDs` to MSF's `encryptionScheme`, allows CENC together with object-level encryption, and uses the DASH-IF Clear Key system ID. Security Considerations and examples (per-Object mapping with switching, SAP timeline, inband events) are new. [[tobbe-einarsson|Einarsson]]'s review on #32 shaped the alignment; the acknowledgments thank him with Simon and Wang.
- **Capability preflight ([PR #29](https://github.com/moq-wg/cmsf/pull/29), Eisenbacher, open since Oct-15, +718/−2).** Before the publisher issues a token, the subscriber reports its decoding, display and content protection capabilities, so the token covers only tracks it can play. It moved here from MSF #214 after Law's review. Asked by [[cullen-jennings|Jennings]] whether the result can go back over MoQ, Eisenbacher answered (Dec-09) that `submitTrack` already allows that, but HTTPS (`submitUri`) stays because most players are subscribe-only and cannot publish before they hold a token.
- **Dual Track+Object initData**: [[will-law|Will Law]]'s design carries init data via both a stable Track property (steady-state init) and an Object property for synchronized mid-track changes such as DASH-period switches and DRM key rotation.
- **First working CMSF muxer/demuxer** in a tracked open-source MoQ implementation landed in [[moq-dev|moq-dev/moq]], under the principle *"CMSF is CMAF with a different catalog format"* — a `hang::Catalog` intermediate representation serializes to MSF or Hang catalog formats.
- **emsg signalling, in -02** ([#34](https://github.com/moq-wg/cmsf/pull/34)). A `cmaf` track's `emsg` catalog field lists the Event Message boxes it may carry, each by `schemeIdUri` and optionally `value`. It is a hint only: a track may carry boxes not listed, a track without the field may still carry them, and an entry does not promise any. The field is not allowed on tracks whose packaging is not `cmaf`.
- **Zapping / fast-switching**: a manifest parameter mimicking HESP, where one track carries more keyframes than others to enable fast switching.
- **Media-format landscape stratified by `initData` semantics**: CMSF carries full CMAF chunks, [[moq-locmaf|LOCMAF]] delta-compresses CMAF chunk metadata, [[moq-loc|LOC]] strips fMP4 entirely, and MSFTS carries MPEG-TS.

# Related

- [[moq-msf]] - Base streaming format
- [[moq-loc]] - Low overhead container
- [[media-packaging]] - Container format discussion

# External Links
- [GitHub repo](https://github.com/moq-wg/cmsf)
- [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-cmsf/)
