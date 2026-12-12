---
title: "CMSF - CMAF Compliant MOQT Streaming Format"
tags: [draft, media, cmaf, streaming-format]
date: 2026-04-10
last_updated: 2026-12-12
status: current
draft_version: "01"
ietf_url: "https://datatracker.ietf.org/doc/draft-ietf-moq-cmsf/"
---

**draft-ietf-moq-cmsf-01** | 19 pages | Submitted 2026-06-03 | [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-cmsf/01/)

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

CMSF originated as **draft-law-moq-carp-00** ("CARP - a CMAF compliant implementation of WARP") submitted by [[will-law]] in November 2025. The draft was adopted by the MOQ working group and published as draft-ietf-moq-cmsf-00 in December 2025. The first revision, **draft-ietf-moq-cmsf-01** — the first since -00 — was submitted to the Datatracker in June 2026.

# ContentProtection Signaling

[PR #18](https://github.com/moq-wg/cmsf/pull/18) (merged Apr 14 by [[will-law]]) added ContentProtection signaling to the CMSF spec. The design, proposed by Torbjörn Einarsson ([[moqlivemock|Eyevinn]]), is roughly based on DASH/DASH-IF content protection signaling:

- Defines `contentProtections` as a top-level array of protection descriptors with `refID`s in the catalog
- Each encrypted track references applicable protections via a `contentProtectionRefIDs` array
- Supports the same attributes as DASH/DASH-IF: Widevine, PlayReady, FairPlay, and ECCP (clear key)
- Addresses [issue #8](https://github.com/moq-wg/cmsf/issues/8)

**Implementations**:
- [[moqlivemock]] — Running implementation with Widevine, PlayReady, and FairPlay at [moqlivemock.demo.osaas.io](https://moqlivemock.demo.osaas.io/warp-player/)
- [[shaka-player]] — [PR #9972](https://github.com/shaka-project/shaka-player/pull/9972) merged Apr 14, adding CMSF contentProtection support

Key rotation is not yet defined — future work can build on this for live catalogs with new `refID`s.

**Clear Key system ID ([PR #31](https://github.com/moq-wg/cmsf/pull/31), opened Dec-01, merged by Law Dec-07).** CMSF requires the ClearKey `systemID` `1077efec-c0b2-4d02-ace3-3c1e52e2fb4b` and says this follows DASH-IF ECCP. [[tobbe-einarsson|Einarsson]] points out that this UUID is the W3C Common SystemID, a PSSH format any DRM system can use, so a Common SystemID box sent for another DRM reads as ClearKey. The PR switches to the DASH-IF Clear Key ID `e2719d58-a985-b3c9-781a-b030af78d30e` (DASH-IF IOP Part 6), keeps the Common SystemID `pssh` box that W3C Clear Key uses for "cenc" init data, and rests the "cbcs" recommendation on FairPlay supporting only cbcs, since DASH-IF allows either scheme. [[moqlivemock]] v0.20.1 and [[warp-player]] v0.18.1 already use the DASH-IF ID.

# Recent Highlights

Day-by-day WG/PR activity lives in [[log|the wiki log]]; this section keeps only durable milestones.

- **LOCMAF as a `locmaf` packaging — by reference, still pending**: CMSF [PR #27](https://github.com/moq-wg/cmsf/pull/27) (open) registers a third `locmaf` packaging mode (between `cmaf` full-chunk passthrough and `loc` codec-elementary frames) by *normative reference* to the standalone [[moq-locmaf|LOCMAF]] draft rather than folding the format text in — so CMSF now spans `cmaf` / `locmaf` / `loc` while LOCMAF stays a sovereign individual draft. The `locmaf` mode carries tagged fields plus unmodified samples so the receiver reconstructs the same CMAF chunk while dropping steady-state overhead to a couple of bytes. The mode picked up its **second implementation** on 2026-09-17, when [[shaka-player]] merged `locmaf` alongside its existing `cmaf` packaging ([PR #10538](https://github.com/shaka-project/shaka-player/pull/10538)) — so a CMSF catalog can now offer both encodings to the same player. With LOCMAF adoption paused after IETF 127, [PR #30](https://github.com/moq-wg/cmsf/pull/30) (Dec-01) offers #27's reference updates (MSF -02, MoQT -23, LOC -05, catalog `version` `draft-02`) without LOCMAF, so either can be merged. **#30 merged on Dec-07**; #27 stays open.
- **Alignment with MSF -02 ([PR #33](https://github.com/moq-wg/cmsf/pull/33), [[will-law|Law]], opened Dec-08, +540/−53, closes [#32](https://github.com/moq-wg/cmsf/issues/32)).** Law's issue listed what MSF -02 changes for CMSF; [[tobbe-einarsson|Einarsson]]'s review on #32 shaped the result. The PR adds a `streamMapping` key for `cmaf` in `packagingMetadata`, with the same name and lowercase values as LOC: `group` (default, all Objects of a Group in one Subgroup) and `object` (each Object in its own Subgroup); subscribers must support both, and datagrams are out of scope for now. All three MSF `initDataList` types become allowed. With `object-property` the CMAF header goes on the first Object of every Group and may change only between Groups, so DRM data such as new `pssh` boxes or a rotated `default_KID` can change without a catalog update. Multi-Variant Fast Track Switching applies to `cmaf`, with one relaxation: a Group may hold several fragments and keyframes. CENC is signaled only by `contentProtectionRefIDs`; `encryptionScheme` (e.g. Secure Objects) can be combined with it. [[gwendal-simon|Simon]] questioned two points (Dec-09): a CMAF track has exactly one header, so a header that changes inside a MOQT track breaks the one-CMAF-track-per-MOQT-track mapping; and extra keyframes inside a Group add no switch points, because the MSF switch-point rule only uses the first Object of a Group. Einarsson agreed with Simon in four review comments the same evening. Key rotation should use in-band `emsg` signalling of when to fetch the next key, as low-latency DASH does to avoid a thundering herd of licence requests, not a new header per Group; C2PA does not need one either. The rule of one keyframe per Group should stay for now, because MSF's switch-point formula counts Objects, not time: a 50 fps and a 25 fps track with equal 2 s Groups have different `keyframeSpacing`, and the formula sends a subscriber from Group G to Group 2G. He also found that the SAP type 3 example (a CRA mid-Group) joins on a non-sync sample and that the rule and the example define its time differently, and proposed an IDR there with the time defined as the SAP time. Last, an alternate group using multi-variant switching is not a CMAF switching set, so CMSF should keep a MUST that equally numbered Groups of a real switching set start at the same decode time, and the conflict between MSF's time-alignment rule and multi-variant switching should be raised in MSF. Law agreed (Dec-10) to limit `cmaf` tracks to the `inline` and `track-property` types. He said `object-property` was meant for long-running live streams that change format, as broadcast channels do between sport, studio and ads, but a CMAF track's header cannot change. Simon then proposed text: a CMAF header stays unchanged for the life of the track, and a publisher that needs a different one publishes a new track. He also proposed that with the `object` mapping each Subgroup ID equal the ID of the one Object it carries. Subgroup IDs set the send order at equal priority and are checked when duplicates are removed, so redundant publishers must agree on them.
- **Capability preflight ([PR #29](https://github.com/moq-wg/cmsf/pull/29), Eisenbacher, open since Oct-15, +718/−2).** Before the publisher issues a token, the subscriber reports its decoding, display and content protection capabilities, so the token covers only tracks it can play. It moved here from MSF #214 after Law's review. Asked by [[cullen-jennings|Jennings]] whether the result can go back over MoQ, Eisenbacher answered (Dec-09) that `submitTrack` already allows that, but HTTPS (`submitUri`) stays because most players are subscribe-only and cannot publish before they hold a token.
- **Dual Track+Object initData**: [[will-law|Will Law]]'s design carries init data via both a stable Track property (steady-state init) and an Object property for synchronized mid-track changes such as DASH-period switches and DRM key rotation.
- **First working CMSF muxer/demuxer** in a tracked open-source MoQ implementation landed in [[moq-dev|moq-dev/moq]], under the principle *"CMSF is CMAF with a different catalog format"* — a `hang::Catalog` intermediate representation serializes to MSF or Hang catalog formats.
- **emsg signaling** design: catalog signaling of EMSG presence so players know to parse ISO boxes, a per-track `scheme_id_uri` indicating the payload, and multiple emsg tags per track.
- **Zapping / fast-switching**: a manifest parameter mimicking HESP, where one track carries more keyframes than others to enable fast switching.
- **Media-format landscape stratified by `initData` semantics**: CMSF carries full CMAF chunks, [[moq-locmaf|LOCMAF]] delta-compresses CMAF chunk metadata, [[moq-loc|LOC]] strips fMP4 entirely, and MSFTS carries MPEG-TS.

# Related

- [[moq-msf]] - Base streaming format
- [[moq-loc]] - Low overhead container
- [[media-packaging]] - Container format discussion

# External Links
- [GitHub repo](https://github.com/moq-wg/cmsf)
- [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-cmsf/)
