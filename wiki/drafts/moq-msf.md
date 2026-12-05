---
title: "MOQT Streaming Format (MSF)"
tags: [draft, media, streaming-format]
date: 2026-04-10
last_updated: 2026-12-05
status: current
draft_version: "02"
ietf_url: "https://datatracker.ietf.org/doc/draft-ietf-moq-msf/"
---

**draft-ietf-moq-msf-02** | **Submitted 2026-11-15, 100 pages** | the first revision since -01 (2026-06-02), realizing the editor's-copy work [[will-law|Will Law]] previewed on-list (*"MSF update"*, 2026-11-12): a new **Security Considerations** section, [[moq-transport|transport-23]] terminology alignment (header extensions → Object Properties, `SUBSCRIBE_DONE` → `PUBLISH_DONE`), a LOC→MOQT `streamMapping`, **Multi-Variant Fast Track Switching**, catalog-references-catalog + an `update` delta op, new fields (`packagingMetadata`, `accessibleWindowTime`, `keyframeSpacing`, a `data` track role), and new IANA (an *"MOQT Streaming Format (MSF) Parameters"* registry group + `MSF_COMPRESSION` = `0x78`) — see Recent Highlights | [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-msf/)
**draft-ietf-moq-msf-01** | Submitted 2026-06-02 | the long-published text through Nov 2026, now superseded by -02
**draft-ietf-moq-msf-00** | 34 pages | Submitted 2026-01-19 | Expires 2026-07-23

# Authors
- [[will-law]] (Akamai)

# Abstract

MSF defines the streaming format for delivering media over [[moq-transport]]. It enables delivery of [[moq-loc]]-compliant media through bitstream fragmentation into independently transmittable objects. Replaces the earlier draft-ietf-moq-warp.

# MSF Packaging Extensions (Individual Drafts)

MSF defines an umbrella for codec/container packaging. As of May 2026, two extension drafts have been proposed:

- **[[moq-cmsf|CMSF (`cmaf`)]]** (`draft-ietf-moq-cmsf-00`, WG) — CMAF-compliant packaging for MSF.
- **[[moq-msfts|MSFTS (`m2ts`)]]** (`draft-gregoire-moq-msfts-00`, individual, **submitted May 6 2026**, 21 pages) — *MPEG-2 Transport Stream Packaging for Media Over QUIC Transport*. Authors: **Paul Gregoire** (Red5) and **[[gwendal-simon]]** (Synamedia). Registers the **`m2ts`** packaging value alongside CMSF; defines 10 m2ts-specific catalog fields including `m2tsPacketSize` (188 or 192 octets), `m2tsProgramNumber`, `m2tsPmtPid`, `m2tsPcrPid`, `m2tsPsiInterval`, `m2tsRandomAccess`, `m2tsTimestampMode`, `m2tsScte35Pid`, and `initData` (Base64-encoded init packets). **First non-CMAF, non-LOC packaging extension** — extends MSF to broadcast/contribution workflows where MPEG-2 TS remains the dominant container.
- **V3C (`v3c`)** (`draft-yuyou-moq-v3c-01`, individual, **posted 2026-11-15**, Informational) — *Transport of V3C Bitstreams over Media over QUIC Transport*. Authors: **Yu You, Serhan Gül, Lukasz Kondrad, Patrice Rondao Alface, Lauri Ilola** (all Nokia). Registers a **`v3c`** MSF packaging type for ISO/IEC 23090-5 Visual Volumetric Video-based Coding (point clouds, MPEG Immersive Video, dynamic meshes): the V3C configuration (VPS) becomes MSF initialization data, each independently consumable V3C component (atlas / occupancy / geometry / attribute / …) becomes its **own MSF track**, a run of composition units from a random-access point becomes a MOQT **Group**, and one component's coded data for one composition unit becomes a MOQT **Object**. Works purely at the streaming-format layer (relays forward opaque Objects, V3C-unaware) and lets receivers selectively subscribe to, prioritize, or omit components. First volumetric-media packaging extension; written against [[moq-transport|transport-23]].

# Key Features

- **Video and audio codec support**: Compatible with LOC packaging
- **Catalog track**: Describes content characteristics via [[catalog-format]]
- **Media and event timeline tracks**: Temporal mapping for synchronization
- **Latency modes**:
  - Real-time: <500ms
  - Interactive: 500-2500ms  
  - Standard: >2500ms
- **[[adaptive-bitrate]]**: ABR switching between time-synchronized tracks
- **Content encryption**: Integration with [[moq-secure-objects]]

# Structure

MSF defines how media is organized into MOQT tracks:
1. **Catalog track** - JSON-based description of all available tracks
2. **Media tracks** - Audio and video encoded with LOC
3. **Timeline tracks** - Wall clock to media time mapping
4. **Event tracks** - Timed metadata (SCTE-35, captions, etc.)

# Incomplete Sections

The draft-00 marks several sections as ToDo:
- Content protection details
- Security considerations — **added in msf-02** via [PR #223](https://github.com/moq-wg/msf/pull/223) (merged Nov-11; the section shipped in the 2026-11-15 I-D)

**Known gap against transport-23** ([issue #237](https://github.com/moq-wg/msf/issues/237), Nov-23): the catalog section (§5) still tells subscribers to use *SUBSCRIBE with a Joining FETCH*, which [[moq-transport]] -23 removed. The issue proposes the -23 replacement: a SUBSCRIBE starting at the Next Object, with FILL_PARAMETERS to fill the current group from its start. [[will-law|Will Law]]'s [#240](https://github.com/moq-wg/msf/pull/240) (Dec-04, open) makes that change.

**Open: paging the media timeline** ([#241](https://github.com/moq-wg/msf/pull/241), Law, Dec-04, +131/−23; fixes [#233](https://github.com/moq-wg/msf/issues/233) from [[gwendal-simon|Gwendal Simon]]). Today the first Object of every media timeline Group repeats all accessible records, which grows without limit on a track with no accessible window (about 43,000 records for a 24-hour event with 2 s Groups). The PR gives each Group one page of records, each record in exactly one Group, and adds an Object property `MSF_MEDIA_TIMELINE_INDEX` (0x7C) on Object 0 listing `[groupId, firstRecord]` for every accessible Group, so a subscriber can fetch only the pages it needs. The approach was approved at IETF 127. Also open: [#239](https://github.com/moq-wg/msf/pull/239) (a usable VOD catalog example), and on [#235](https://github.com/moq-wg/msf/issues/235) Law proposes removing the reserved `cat` URI key in favour of the explicit `%token%` variable substitution.

# Recent Highlights

Day-by-day WG/PR activity lives in [[log|the wiki log]]; this section keeps only durable milestones.

- **Seven-PR merge batch into the editor's copy on deadline day (2026-11-02), with no -02 submitted.** [[will-law|Will Law]] merged a set of long-open PRs that closed eight issues:
  - **Multi-Variant Fast Track Switching**, the renamed "zapping" section ([#122](https://github.com/moq-wg/msf/pull/122), [[suhas-nandakumar|Suhas]], open since Feb; closes #109/#110).
  - A **LOC → MOQT stream mapping via `packagingMetadata`** ([#211](https://github.com/moq-wg/msf/pull/211), closes #200).
  - **Required track fields per (packaging, role)** ([#212](https://github.com/moq-wg/msf/pull/212), closes [[luke-curley|kixelated]]'s #139).
  - Wallclock-reference and `depends` updates ([#216](https://github.com/moq-wg/msf/pull/216), closes #203).
  - Media-timeline catalog requirement fix ([#217](https://github.com/moq-wg/msf/pull/217), closes #213).
  - **`accessibleWindowTime`**, the DVR answer ([#218](https://github.com/moq-wg/msf/pull/218), closes #205).
  - Media-timeline generation/modification clarifications ([#219](https://github.com/moq-wg/msf/pull/219), closes #204).
  - **The pre-release cleanup then finished in a Nov-9→12 merge run**, draining the open-PR queue: [#222](https://github.com/moq-wg/msf/pull/222) *"Multiple bug & logic fixes ahead of draft release"* (+281/−243, merged Nov-9), **[#223](https://github.com/moq-wg/msf/pull/223) adding a Security Considerations section** (+163/−5, merged Nov-11 — filling a long-standing draft-00 ToDo), [#224](https://github.com/moq-wg/msf/pull/224) *"Improve and update the Introduction"* (+42/−12, merged Nov-11), [#221](https://github.com/moq-wg/msf/pull/221) (namespace-syntax clarification, +7/−1, merged Nov-12), and finally **[#234](https://github.com/moq-wg/msf/pull/234) *"Add change log"*** (+131/−3, merged Nov-12 — the from-draft-01 change log). **Only [#220](https://github.com/moq-wg/msf/pull/220) (track role → track type, drop `mimeType`; the merge of #212 explicitly undid a role→type rename) remains open.** The editor's copy is now the complete -02 content.
  - **msf-02 posted to the datatracker 2026-11-15 (100 pages)** — the first revision since -01 (2026-06-02), realizing the whole editor's-copy change log [[will-law|Will Law]] had previewed on-list (*"MSF update"*, 2026-11-12; [preview](https://moq-wg.github.io/msf/draft-ietf-moq-msf.html)) once the IETF 127 submission window reopened. The I-D Action announced it Nov-15. Contents of -02: the new **Security Considerations** (e.g. a `trackBaseKey` MUST NOT appear in a catalog unless the catalog is end-to-end encrypted, decompressed-size bounding, catalog reference-cycle detection); **alignment with [[moq-transport|transport-23]] terminology** (header extensions → Object Properties, `SUBSCRIBE_DONE` → `PUBLISH_DONE`); a new **LOC→MOQT stream mapping** with group/object modes via a `streamMapping` key; **Multi-Variant Fast Track Switching** (the subscriber-side consumer of this is now [[moq-fast-switching|`draft-ugur-moq-fast-switching-01`]], posted the same day); catalogs that may reference other catalogs plus an **`update` delta operation**; new catalog/track fields (`packagingMetadata`, `accessibleWindowTime` DVR window, `keyframeSpacing`, a `data` track role); and **IANA changes** — a new *"MOQT Streaming Format (MSF) Parameters"* registry group and **`MSF_COMPRESSION` assigned type `0x78`**. Only [#220](https://github.com/moq-wg/msf/pull/220) (track role → track type, drop `mimeType`) remained open at submission.
- **Catalog track namespace/name moved to JSON arrays with a defined byte-mapping — [PR #210](https://github.com/moq-wg/msf/pull/210) (merged 2026-10-28, +178/−35).** [[will-law|Will Law]]'s refactor changes catalog **track namespace and name from strings to JSON arrays**, states their uniqueness and inheritance rules, and — the durable fix — **defines how the namespace/name fields map to byte sequences** on the wire (all catalog examples updated). It **closes [issue #209](https://github.com/moq-wg/msf/issues/209)** (JSON name/namespace → bytes was unspecified) and **[catalog-format#45](https://github.com/moq-wg/catalog-format/issues/45)** (should the catalog constrain namespace/name grammar). Together with #169 below, these are the first substantive MSF-repo merges since the July-28 IANA-cleanup batch.
- **"One Object = one Stream" contradiction — resolved [msf#215](https://github.com/moq-wg/msf/issues/215) (filed 2026-10-21, closed 2026-10-28).** MSF-01 §6 said *"each MOQT Object MUST be mapped to a new MOQT Stream"*. Read literally, that meant one QUIC stream per frame or CMAF chunk, which contradicted moq-transport, [[moq-loc|LOC]] §4 and every implementation. [[giovanni-marzot|Giovanni Marzot]] raised it on Slack during imquic↔aiomoqt LOC interop, and [[will-law|Will Law]] filed the issue. It was **fixed by [PR #169](https://github.com/moq-wg/msf/pull/169) *"Update MOQT mapping details in media transmission section"*** (the long-open May-26 PR, finally merged 2026-10-28), which relaxes the mapping text so an Object need not open a new Stream. In the original thread Law also confirmed the catalog `version` changed from an integer (MSF-00) to a string (-01), with `"draft-xx"` recommended until the RFC.
- **MSF draft-01 published** — the first revision since -00, authored by [[will-law|Will Law]] (Akamai) and [[suhas-nandakumar|Suhas Nandakumar]] (Cisco); it absorbed Will Law's large May 2026 editorial sprint. MSF's revision cadence runs at roughly four months, consistent with it being a packaging-format rather than a wire-protocol spec.
- **Init-data design settled toward static inits with a typed, extensible representation — and landed in the draft text 2026-07-14.** Experimental `initTrack` support was reverted (Issue #153): MSF keeps statically declared inits, a track with no `initData` MUST be self-initializing, and mid-stream parameter re-init relies on AVC3 self-initializing segments — which do not work for Safari/FairPlay pipelines that require `avc1`/`hvc1` parameter sets in the sample entry. Init data then moved to a typed `initDataList` (named `{id, type, data}` references) and on to a dual **Track + Object** initData design: a stable Track property for steady-state init plus an Object property for synchronized mid-track changes (period switches, DRM key rotation) — the machinery [[moq-locmaf|LOCMAF]] and the LOCMAF→[[moq-cmsf|CMSF]] packaging plan rely on. [[will-law|Will Law]] merged this into the repo on **2026-07-14** as a three-PR cluster — [PR #186](https://github.com/moq-wg/msf/pull/186) adds the Track + Object init-data properties (retiring `initTrack`, closing #153), [PR #187](https://github.com/moq-wg/msf/pull/187) clarifies track cloning + delta-update rules (closing #183), [PR #189](https://github.com/moq-wg/msf/pull/189) fixes typos — closing #153/#178/#183 just before MSF's IETF-126 (Vienna, Friday) slot.
- **IANA early review + registry cleanup (2026-07-16/17).** IANA's Amanda Baber filed an early review of msf-01 ([IANA #1456080], part of a coordinated five-document sweep across the MoQ set — see [[moq-transport]]): §14.2 is missing a registry-group name / Change Controller / RFC 8126 designated-expert guidance, §14.3 references registries whose names don't line up with transport-19, and §14.4 needs the Private-Use range upper limit clarified. [[will-law|Will Law]] opened a four-PR cleanup batch July 17 — [PR #192](https://github.com/moq-wg/msf/pull/192) *update normative references + IANA registries* (closing the [issue #191](https://github.com/moq-wg/msf/issues/191) IANA tracker), [PR #193](https://github.com/moq-wg/msf/pull/193) catalog-object publishing guidelines, [PR #194](https://github.com/moq-wg/msf/pull/194) add a `data` reserved track role, [PR #195](https://github.com/moq-wg/msf/pull/195) event-timeline JSON-example fixes — the pre-WGLC registry hygiene ahead of Vienna. **Two of these merged 2026-07-28** — [#194](https://github.com/moq-wg/msf/pull/194) landing the new **`data` reserved track role** (+14/−13) and [#193](https://github.com/moq-wg/msf/pull/193) the updated **catalog-object publishing guidelines** (+8/−2) — the first MSF-repo merges since the July-14 init-data cluster.
- **Mandatory baseline fields added.** Responding to [[luke-curley|kixelated]]'s objection that "everything is optional," MSF made `sampleRate`+`channels` required for audio and `codec`+`width`+`height` required for video, added Maximum GOP Duration / Maximum Group Duration / Average Bitrate properties, and redefined `bitrate` as a maximum — moving MSF from an optional-hints catalog toward a subscribe-decision oracle with a mandatory baseline.
- **Wall-clock concern resolved via `targetBuffer`.** kixelated's long-open "wall clock is problematic" issue (#150) was closed not by removing the wall clock but by adding a per-track `targetBuffer` property that gives subscribers explicit end-to-end buffer-depth guidance independent of publisher-clock accuracy.
- **Catalog compression resolved as publisher-decides.** Compression is signaled via Track/Object Properties chosen by the publisher rather than a subscriber-negotiated Accept-Encoding; [[victor-vasiliev|Vasiliev]] ruled Accept-Encoding incompatible with MoQ's publisher-to-subscriber fan-out (data cannot flow subscriber→publisher on a shared relay path).
- **Two open design questions from [[luke-curley|kixelated]]** remain -02 backlog inputs: sequence-aligned groups across tracks are seen as too restrictive (Issue #155) — proposal is to require shared PTS but loosen group alignment, letting [[moq-cmsf|CMSF]] keep alignment for HLS/DASH back-compat; and static-vs-dynamic catalogs (Issue #188) — static-track container formats (fMP4/FLV/MPEG-TS/HLS) cannot add or remove tracks mid-stream while MSF lets tracks change at any time, causing a consumer race condition, so kixelated asks MSF for a way to signal that no more tracks will be added/removed/modified.
- **Event-timeline formats have been spun out of MSF as three individual drafts.** The direction predicted from the May 2026 PR #133 discussion — SCTE-35, WebVTT, and IMSC1 each becoming separate individual drafts under an MSF Event-Timeline-Extensions umbrella (parallel to the [[moq-msfts|MSF Packaging Extensions]] pattern), with CEA-608/708 accessibility metadata staying in MSF — was realized on **2026-07-06** when [[will-law|Will Law]] (Akamai) + [[suhas-nandakumar|Suhas Nandakumar]] (Cisco) submitted all three as `-00` individual drafts: **`draft-wilaw-moq-scte35-event-timeline-00`** ("SCTE35 transmission over MSF Event Timeline", 9 pp — binary + XML SCTE-35 ad/event signals over MSF Event Timeline tracks), **`draft-wilaw-moq-webvtt-msf-00`** ("WebVTT Packaging for MOQT Streaming Format", 8 pp — WebVTT cues packaged as JSON records on the event timeline), and **`draft-law-moq-imsc1-msf-00`** ("IMSC1 Packaging for MOQT Streaming Format", 8 pp — IMSC1 captions with a simplified JSON cue mode and a full XML document mode). These surfaced quietly in the July-6 draft wave alongside transport-19 and the Cisco MOCHA/TEMPO suite. **A fourth event-timeline-based individual draft joined the set 2026-09-03**: [[steven-riedl|Steven Riedl]]'s **`draft-riedl-moq-ad-creative-signaling-00`** (*"Ad Creative Signaling over the MSF Event Timeline"*) — signalling ad-creative boundaries as event-timeline entries, bringing the ad-supported-streaming / SSAI operator perspective onto the standards track. Not WG-adopted.
- **Catalog-namespace delimiter inconsistency ([issue #208](https://github.com/moq-wg/msf/issues/208), Will Law, 2026-09-04).** The catalog namespace uses a slash (`/`) for tuple boundaries while MoQ addressing uses a dash (`-`) — a naming inconsistency to reconcile. New, no PR yet.
- **First runtime and validation exercises.** [[moq-dev|moq-dev/moq]] became the first implementation to land MSF-01 support in code (behind a version-agnostic snapshot); [[tobbe-einarsson|Tobbe]]'s CUE-schema catalog validator ([Eyevinn/msf-catalog-validator](https://github.com/Eyevinn/msf-catalog-validator)) is the first machine-validation feedback loop into the MSF/CMSF specs, and surfaced example/version bugs since fixed.

# Related

- [[moq-transport]] - Underlying transport protocol
- [[moq-loc]] - Container format used by MSF
- [[moq-cmsf]] - CMAF-compliant variant of MSF
- [[catalog-format]] - Catalog specification
- [[media-packaging]] - Container format comparison

# External Links
- [GitHub repo](https://github.com/moq-wg/msf)
- [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-msf/)
