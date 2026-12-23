---
title: "Redundant Publishers for MoQ (moq-redundant-publishers)"
tags: [draft, individual, transport, relay, redundancy, properties, media]
date: 2026-12-03
last_updated: 2026-12-23
status: current
draft_version: "00"
ietf_url: "https://datatracker.ietf.org/doc/draft-simon-moq-redundant-publishers/"
---

**draft-simon-moq-redundant-publishers-00** | Individual submission (Standards Track) | **-00 posted 2026-12-03** | 17 pages | expires 2027-06-06 | [Datatracker](https://datatracker.ietf.org/doc/draft-simon-moq-redundant-publishers/) · [Editor's copy](https://gwendalsimon.github.io/draft-simon-moq-redundant-publishers/draft-simon-moq-redundant-publishers.html) · [GitHub](https://github.com/gwendalsimon/draft-simon-moq-redundant-publishers)

# Authors
- [[gwendal-simon|Gwendal Simon]] (Quortex)
- [[steven-riedl|Steven Riedl]] (Paramount)

# Abstract

Live services run redundant encoders. Their copies of a Track are interchangeable but not byte-identical, and [[moq-transport|MOQT]] treats two different Objects at one Location as a Malformed Track, so a relay that receives both copies ends the Track. The draft defines **REDUNDANT_PUBLISHERS**, a Mandatory Track Property by which the Original Publishers declare that their copies can differ. A relay that supports it delivers **each Group from one Original Publisher** and continues the Track when one of them fails.

The draft is the first written use of Mandatory Track Properties. [[alan-frindell|afrind]] had proposed removing them unless a concrete user appeared by IETF 127; Simon's editor's copy (Nov-19) was that example, and the Nov-30 interim kept the mechanism. It targets draft-ietf-moq-transport-23.

# Key Technical Details

- **REDUNDANT_PUBLISHERS** (Track Property, type TBD in the Mandatory range 0x4000–0x7FFF). Its value is a **Selection Timeout** in milliseconds. Every Original Publisher of the Track sends it, with identical Track Properties.
- **PUBLISHER_TAG** (Object Property, required on every Normal Object, including datagrams). A 21-bit tag: the low 16 bits of the publisher's start time in ms plus a 5-bit nonce. A restart without state gets a new tag. Relays forward and cache it unchanged, so the tag follows an Object through any number of hops and into FETCH responses.
- **PUBLISHER_ROLE** (optional Object Property, 0–127). 0 is the main publisher and higher values are backups. A publisher may raise its role for one Group, for example one it knows to contain encoding artifacts. A missing role counts as 127.
- **REDUNDANT_PUBLISHERS_SUPPORTED** (Setup Option, zero length). Both endpoints include it in SETUP. This is the per-property Setup Option that moq-transport [#2078](https://github.com/moq-wg/moq-transport/pull/2078) now requires of every Mandatory Track Property.
- **TRACK_PROPERTY_MISMATCH** (new REQUEST_ERROR code): a relay rejects a source whose Track Properties differ from those of the sources it already uses.

# Relay behavior

- **One source per Group.** After the first Object of a Group arrives, the relay holds all copies for the Selection Timeout, then binds the Group to the source with the lowest role (earliest arrival breaks ties). A timeout of 0 means first source wins. The wait adds at most the timeout to the Group's latency.
- **Never mix.** All Subgroups and datagrams of a Group share the binding. Objects from other sources are discarded without comparison, so they never make the Track malformed. Malformed-Track checks still apply within one source.
- **Truncate on failure.** If the source fails mid-Group, the relay does not complete the Group from another source. It resets the open Subgroup streams (RESET_STREAM_AT recommended), records the rest of the Group as **Gone** and binds the next Group afresh. Subscribers lose at most the tail of one Group. This is an exception to the MOQT rule that only the Original Publisher originates Gone.
- **Cache fill and FETCH** follow the binding: missing Objects of a bound Group are requested only from that Group's source. A multi-Group FETCH can bind different Groups to different sources. The tag check catches a Group whose upstream binding has ended: a mismatching tag is discarded and the Group is truncated.
- **A malformed source is a failed source.** Downstream subscriptions continue while another source remains.
- **End of Track** is forwarded only when every source has ended, with the largest Location received, and never at or below an Object the relay already delivered.
- **Players** that receive the Track over one session need no new data-plane behavior. They only have to recognize the property and advertise the Setup Option. A player connected to two relays binds each Group to one session, as a relay does.

# Open issues listed in the draft

- A relay selects a source per Track, so the tracks of one broadcast can come from different encoders ([#14](https://github.com/gwendalsimon/draft-simon-moq-redundant-publishers/issues/14)).
- Prior Group ID Gap from one source can cover a Group another source delivered ([#19](https://github.com/gwendalsimon/draft-simon-moq-redundant-publishers/issues/19)).
- A FETCH or fill parameter carrying the tag would let an upstream relay complete a Group from the same Original Publisher ([#16](https://github.com/gwendalsimon/draft-simon-moq-redundant-publishers/issues/16)).

# Relationship to other work

- **Media background**: the model is redundant encoding and packaging for segmented live media as standardized for DASH (REaP, ISO/IEC 23009-9), where redundant encoders give interchangeable segments the same name. The draft also cites Netflix's live-origin experience that mixing segments from two pipelines causes audio and video glitches, which is why it binds whole Groups.
- **[[moq-transport]]**: replaces five relay behaviors for such Tracks (multi-publisher deduplication, cross-publisher Malformed Track checks, termination on a Malformed Track, Gone only from upstream, and PUBLISH_OK for a source with differing Track Properties). [[alan-frindell|Frindell]] closed transport issue [#2003](https://github.com/moq-wg/moq-transport/issues/2003) (terminating downstream subscriptions on a Malformed Track is too strong with several publishers) on 2026-12-22 in favour of this extension, which handles that case for Tracks that opt in. It also interacts with [#2059](https://github.com/moq-wg/moq-transport/issues/2059): a relay must not set INCLUDE_PROPERTIES to 0 towards a source of the Track, because it compares each source's Track Properties.
- **Security**: role and tag are preferences and identifiers, not credentials. Any authorized publisher can claim role 0 or copy another's tag. Per-Object signatures still verify within a Group, but a verifier must accept each publisher's key.

# Related

- [[moq-transport]], [[gwendal-simon]], [[steven-riedl]], [[discussions-2026-12]]
