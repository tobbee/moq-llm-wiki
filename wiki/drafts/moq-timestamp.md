---
title: "MoQ Object Timestamp Extension"
tags: [draft, transport, extension, timestamp, individual]
date: 2026-06-13
last_updated: 2026-11-29
status: current
draft_version: "01"
ietf_url: "https://datatracker.ietf.org/doc/draft-lcurley-moq-timestamp/"
---

> **2026-10-06 note**: **A second timestamp draft exists — and the Oct-6 list discussion framed the two as layerable, not strictly rival.** [[alan-frindell|Alan Frindell]] (Meta) and [[ian-swett|Ian Swett]] (Google) posted **[[moq-timestamp-properties|`draft-frindell-moq-timestamp-00`]]** ("Timestamp Properties for MOQT", 2026-10-05, 13 pp) and announced it on-list the same day. It covers the same ground as this draft — object presentation time for age-based relay decisions — but with a **richer, property-only** design: four Track properties (**TIMESCALE** required; **CLOCK_ID**, **TIMESTAMP_ORIGIN**, **TIMESTAMP_MAPPING** optional) plus an **OBJECT_TIMESTAMP** object property, with an origin/delta compression scheme and a mapping that can derive timestamps from object IDs. This draft (lcurley's) remains the minimal **Timescale / Timestamp / Duration** triple framed on the LOC-registered properties. In the *"Timestamp Draft"* thread (Oct-6) [[alan-frindell|Frindell]] described his draft as **factoring timestamps out as a reusable property layer** others build semantics on; [[luke-curley|Curley]] welcomed timestamps broadly (and noted he dropped **DURATION** in favour of a timestamped empty frame at each group's end); and [[aman-sharma|Aman Sharma]] wrote **[[moq-end-to-end-delivery-timeout|`draft-sharma-moq-end-to-end-delivery-timeout`]]** on top of the timestamp work. Which design (or a merge) the WG adopts is still open for the Seattle interim; see [[moq-timestamp-properties]], [[moq-end-to-end-delivery-timeout]], [[discussions-2026-10]].
>
> **2026-08-05**: **`draft-lcurley-moq-timestamp` bumped to -01 (2026-08-04, 6 pages)** by [[luke-curley|Luke Curley]], submitted in the same ~02:08 UTC batch as the new [[moq-cluster|`draft-lcurley-moq-cluster-00`]] and [[moq-hang|`draft-lcurley-moq-hang-02`]]. The -01 abstract **re-frames the extension around the [[moq-loc|LOC]]-registered properties**: it now specifies "the transport-level use of the **TIMESTAMP and TIMESCALE properties registered by [loc]**, independent of the LOC container itself" — a track-level **Timescale** establishing units and an object-level **Timestamp** carrying presentation time — rather than defining its own property IDs. That change follows the **LOC-04 registry fix** (published July 20, which relocated the LOC Timestamp code point) and moq-dev's in-code adoption of it ([PR #2581](https://github.com/moq-dev/moq/pull/2581)), so the draft and the moq-dev wire now cite the same LOC registration. The core goal is unchanged: exposing media time to the transport lets [[relays]] make consistent age-based drop/timeout decisions without parsing the container. Individual submission, not WG-adopted. See [[moq-loc]], [[moq-dev]], [[discussions-2026-08]].
>
> **2026-06-13**: **New individual I-D — `draft-lcurley-moq-timestamp-00` posted June 12 2026** by [[luke-curley|Luke Curley]] (expires Dec 14 2026), out of the formal London interim. It lifts the per-frame timestamp+duration carriage Luke merged on the moq-lite-05 wire ([[moq-dev|moq-dev/moq]] [PR #1681](https://github.com/moq-dev/moq/pull/1681), June 12) into a **portable, container-agnostic [[moq-transport]] extension**: a track-level **Timescale** property + an object-level **Timestamp** property + an optional **Duration** property, so that **relays can make consistent age-based drop/timeout decisions without parsing the media container**. It is the concrete spec behind [[martin-duke|Martin Duke]]'s June-12 mailing-list thread *"How timestamps totally solve delivery timeout"* — the same delivery-timeout question behind the June-11 close of moq-transport [Issue #1489](https://github.com/moq-wg/moq-transport/issues/1489) and the long-running `TIMESTAMP` / `SUBGROUP_DELIVERY_TIMEOUT` property work in draft-18 §15.8. Individual submission, not yet WG-adopted. See [[discussions-2026-06]], [[moq-transport]], [[moq-dev]].

**draft-lcurley-moq-timestamp-01** | Individual submission | -00 posted 2026-06-12, **-01 posted 2026-08-04** | 6 pages | [Datatracker](https://datatracker.ietf.org/doc/draft-lcurley-moq-timestamp/)

# Authors
- [[luke-curley|Luke Curley]]

# Abstract

This extension for [[moq-transport]] defines how to attach **media presentation timestamps and durations to objects**. Without a common timestamp, intermediate [[relays]] cannot reason about object age uniformly — buffering, jitter, and clock differences mean each hop might drop or time out objects inconsistently. By carrying a timestamp on the object itself, every relay along the path makes the **same age-based decision** (drop, prioritize, or apply a delivery timeout) regardless of where it sits, and **without having to parse the media payload / container** to recover timing.

# Key Technical Details

Three key-value pairs:

- **Timescale** (track-level property) — establishes the time unit for timestamps on the track (e.g. ticks per second), so timestamps are integers rather than fractional seconds.
- **Timestamp** (object-level property) — the object's presentation time, in `Timescale` units.
- **Duration** (object-level property, optional) — how long the object's media is presented for.

Because timing lives in transport-layer properties rather than inside the codec/container payload, the extension is **container-agnostic**: it works the same whether the payload is [[moq-loc|LOC]], CMAF, or any other packaging, and a relay never needs to crack open the media to apply age-based logic.

The three properties above describe the **published -01**. The editor's copy has since moved to a different design (next section).

# Editor's copy: "MoQ ID Timestamps" (unpublished -02/-03)

The draft source in the moq-dev repo ([`drafts/draft-lcurley-moq-timestamp.md`](https://github.com/moq-dev/moq/blob/main/drafts/draft-lcurley-moq-timestamp.md)) is now titled **"MoQ ID Timestamps"**. Its changelog lists a -02 and a -03, but neither has been submitted to the Datatracker, which still shows -01. Timestamps move out of object properties and into the IDs. This is the "Group ID + Object ID is the timestamp" idea [[luke-curley|Curley]] floated after IETF 127.

- **`ID_TIMESCALE`** (`0x40B70`, track property) gives Group and Object IDs a unit (ticks per second). It replaces LOC's `TIMESCALE` (`0x08`), so LOC tracks and ID-timed tracks can coexist. A track without it is **untimed**, and there is no default timescale.
- **Group ID = the group's start time.** An object's timestamp is `Group ID + Object ID − TIMESTAMP_TIE`, where **`TIMESTAMP_TIE`** (`0x40B72`, object property) is sent only when it is non-zero. Frames that share a timestamp (parameter sets, multi-slice pictures) take consecutive Object IDs and a tie value. When timestamps strictly increase, no per-object property bytes are sent.
- **The timestamps are decode times and never decrease within a group.** A B-frame stream stamps decode time and carries the presentation offset in its container (e.g. a CTS offset). This differs from -01, which carried presentation time.
- **Object IDs are derived in order from the group's first object**, so every copy of a group yields the same IDs, also after failover. A relay that lacks the first object must fetch it or refuse. Datagrams carry the timestamp in the Group ID with Object ID 0.
- **Age-based dropping** compares Group IDs, and a group may be dropped once a newer group supersedes it and an age threshold is reached. The newest group never expires. Untimed tracks may only use arrival time at the hop.

[[moq-dev]] implements this at transport draft-23 ([#9794](https://github.com/moq-dev/moq/pull/9794), Nov-28) and creates every group from its frame 0 ([#9848](https://github.com/moq-dev/moq/pull/9848), Nov-29). Draft-18 to -22 keep the old `TIMESCALE` with dense Object IDs as a temporary shim. For media, the main change is that Object IDs on a timed track are sparse timestamp offsets, not frame counters, so a player cannot count frames by Object ID on such a track.

# Relationship to other work

- **moq-lite-05 wire (implementation precursor)**: [[moq-dev|moq-dev/moq]] [PR #1681](https://github.com/moq-dev/moq/pull/1681) (MERGED June 12) already carries per-frame **timestamp + duration** on the moq-lite-05 FRAME wire and negotiates lite-05 by default. This I-D is the standards-track, [[moq-transport]]-extension form of that change.
- **Delivery timeout**: directly motivated by [[martin-duke|Martin Duke]]'s *"How timestamps totally solve delivery timeout"* list thread (June 12) — object timestamps give relays a uniform basis for delivery-timeout / age-drop decisions, the gap behind moq-transport [Issue #1489](https://github.com/moq-wg/moq-transport/issues/1489) (Reconnect/delivery timeout, CLOSED June 11).
- **Draft-18 property codepoints**: overlaps the existing draft-18 `TIMESTAMP` (0x06) / `TIMESCALE` (0x08) property assignments in [[moq-transport]] §15.8 and the [[moq-loc|LOC]] property-ID coordination dispute ([moq-wg/loc Issue #20](https://github.com/moq-wg/loc/issues/20)) — codepoint alignment will be a question if/when this is taken up by the WG.

# Notes

This is an individual submission by Luke Curley (not yet adopted by the MOQ working group). Posted June 12 2026 during the formal London interim. It is one of several Luke Curley individual drafts ([[moq-lite]], [[compressed-mp4]]) that prototype mechanisms first in the moq-dev/moq stack and then surface as portable transport extensions.

# Links

- **Datatracker**: https://datatracker.ietf.org/doc/draft-lcurley-moq-timestamp/
- **Discussion**: moq@ietf.org mailing list (*"How timestamps totally solve delivery timeout"*, June 12 2026)
