---
title: "MoQ Solicit Extension (moq-solicit)"
tags: [draft, individual, transport, discovery]
date: 2026-09-27
last_updated: 2026-12-09
status: current
draft_version: "01"
ietf_url: "https://datatracker.ietf.org/doc/draft-lcurley-moq-solicit/"
---

**draft-lcurley-moq-solicit-01** | Individual submission (not WG-adopted) | posted **2026-12-08** | 5 pages | Informational | expires 2027-06-11 | [Datatracker](https://datatracker.ietf.org/doc/draft-lcurley-moq-solicit/)

**Author**: [[luke-curley|Luke Curley]] (kixelated@gmail.com)
**Extends**: [[moq-transport]] (references draft-23)
**Implementation**: [[moq-dev]] (Rust `moq-net`, TypeScript `@moq/net`)
**Previous revision**: -00 (2026-09-24, 7 pages)

# Abstract (as published in -01)

> This document defines an extension for MoQ Transport [moqt] that lets an endpoint declare that advertisements to it must be solicited with SUBSCRIBE_NAMESPACE. An endpoint that declares nothing continues to receive unsolicited PUBLISH_NAMESPACE, matching unextended peers.

# Problem

[[moq-transport]] has two discovery mechanisms: unsolicited PUBLISH_NAMESPACE and solicited SUBSCRIBE_NAMESPACE (answered with NAMESPACE). Nothing on the wire says which one a peer expects, so both guesses fail somewhere:

- If an endpoint withholds PUBLISH_NAMESPACE until asked, a publisher connected to a relay that never asks stays silent.
- If it sends PUBLISH_NAMESPACE unasked, a publish-only peer receives every namespace a relay knows.

Implementations handle this today with out-of-band configuration. The extension replaces that with a declaration in SETUP. The draft says this is not a role: it states what an endpoint wants delivered to it, whether it publishes, subscribes or relays.

# What It Defines

**SOLICIT Setup Option**, key `0x40B5A` (even, so a bare varint), value 0 or 1.

- **1**: advertisements to the sender must be solicited.
- **0, or option absent**: unsolicited advertisements are allowed. This is the default, so peers that do not know the extension keep working.
- A receiver treats any non-zero value as 1. Each direction declares its own value.

Definitions: an advertisement is *solicited* when it arrives on a SUBSCRIBE_NAMESPACE stream the receiver opened. On moq-transport versions with a NAMESPACE message, PUBLISH_NAMESPACE is always unsolicited, even when its namespace falls under a prefix the receiver subscribed to. On earlier versions the two cannot be told apart.

# Rules (-01)

- A peer that implements the extension and receives SOLICIT = 1 must not send unsolicited PUBLISH_NAMESPACE for the rest of the session. It still answers SUBSCRIBE_NAMESPACE with NAMESPACE.
- An endpoint must process the peer's SETUP before sending its first unsolicited PUBLISH_NAMESPACE.
- An endpoint that declared 1 and still receives an unsolicited PUBLISH_NAMESPACE processes it as usual.
- A namespace learned both unsolicited and through SUBSCRIBE_NAMESPACE is one advertisement until both are withdrawn.
- SOLICIT carries no authorization meaning. An absent or zero value does not grant the right to learn namespaces.

# Changes in -01 (from -00)

- **Enforcement removed.** In -00, an endpoint that declared 1 had to close the session with a protocol violation if a peer that had itself sent the option still sent an unsolicited PUBLISH_NAMESPACE. In -01 the receiver just processes the message. -00's advice to send SOLICIT = 0 rather than omit it, so a peer could be identified as implementing the extension, went with it.
- **Duplicate advertisements merged.** -00 said an endpoint should not advertise the same namespace both ways on one session. -01 drops that advice and says the receiver holds one advertisement until both are withdrawn.
- **Shorter text.** -00's discussion of why SUBSCRIBE_NAMESPACE should always be sent is removed. The draft went from 7 to 5 pages. The moq-transport reference moves from draft-21 to draft-23.

The wire (option key and values) is unchanged.

# Implementation

[[moq-dev]] implements the SOLICIT option in Rust `moq-net` (`rs/moq-net/src/ietf/solicit.rs`) and TypeScript `@moq/net`. moq-net declares SOLICIT = 1 on its sessions because it sends SUBSCRIBE_NAMESPACE for every prefix it wants discovered.

# Context

- **2026-09-24**: -00 posted in Curley's eight-document IETF-127 cutoff batch: new drafts [[moq-e2ee]], moq-solicit, [[moq-flate]] and [[moq-mpegts]], plus revisions of [[moq-hang|hang-03]], [[moq-lite|lite-06]], [[moq-msfts|msfts-01]] and [[moq-cluster|cluster-01]]. See [[discussions-2026-09]].
- **2026-10-01**: moq-transport merged the namespace-discovery restructuring [#1946](https://github.com/moq-wg/moq-transport/pull/1946) ("Restructure Publisher and Namespace Discovery").
- **2026-12-08**: -01 posted with 11 other Curley drafts. They include the new [[moq-hidden]] and [[moq-namespace-count]], which also extend moq-transport namespace discovery.

# Related
- [[moq-transport]] — the extended protocol; see the discovery restructuring in [#1946](https://github.com/moq-wg/moq-transport/pull/1946)
- [[publish-subscribe]] — `PUBLISH_NAMESPACE` / `SUBSCRIBE_NAMESPACE` flow
- [[moq-cluster]] — sibling relay-mesh extension
- [[moq-hidden]] — sibling extension that hides `.`-prefixed namespaces from discovery
- [[relays]] — the endpoints most likely to declare SOLICIT = 1
