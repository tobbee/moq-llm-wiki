---
title: "Client/Server Sockets over MoQ (moq-socket)"
tags: [draft, individual, transport, moq-lite, sockets, relay, namespaces]
date: 2026-12-09
last_updated: 2026-12-09
status: current
draft_version: "00"
ietf_url: "https://datatracker.ietf.org/doc/draft-lcurley-moq-socket/"
---

**draft-lcurley-moq-socket-00** | Individual submission (Informational) | **-00 posted 2026-12-08** | 13 pages | expires 2027-06-11 | [Datatracker](https://datatracker.ietf.org/doc/draft-lcurley-moq-socket/) · [Editor's copy](https://github.com/moq-dev/moq/blob/main/drafts/draft-lcurley-moq-socket.md) · [Rendered](https://doc.moq.dev/draft/moq-socket)

This is an individual draft, **not a WG document**. It was posted in [[luke-curley|Luke Curley]]'s batch of 2026-12-08 (22:11 UTC), together with [[moq-hidden]] and [[moq-namespace-count]] (also new). The source entered the moq-dev repo on 2026-12-02 ([#9817](https://github.com/moq-dev/moq/pull/9817)). The acknowledgments say it was drafted with the help of Gemini and Claude.

# Author
- [[luke-curley|Luke Curley]] ([[moq-dev]])

# Summary

MoQ is built for 1-to-N, pull-based delivery. Many applications on the same network also need 1-to-1 client/server flows: RPCs, remote control, device access, TCP tunnels. A dedicated bidirectional primitive would need new messages, routing, flow control and authorization at every hop.

The draft instead builds point-to-point **sessions from two ordinary tracks**, one published by each side. It defines a rendezvous convention (namespaces, track names, a mutual-subscribe handshake), replay protection, and one framing: a reliable byte stream with TCP semantics (`stream`). It needs **no wire extension**, so sessions cross unmodified relays and CDNs and use the existing namespace-prefix authorization. It applies to both [[moq-transport]] (draft-23) and [[moq-lite]] (the normative reference is lite-06; parts refer to lite-07 features).

The cost is one extra round trip at session setup and one namespace advertisement per active client.

# How it works

## Namespaces and roles

- Each endpoint has an **Endpoint ID**: one non-empty path segment without `/` or `\`. Servers usually use a well-known name; clients an identity-derived or random ID.
- **Role layout**: server namespace `<prefix>/.server/<id>`, client namespace `<prefix>/.client/<id>`. With the role before the ID, simple prefix grants can authorize listeners and dialers separately.
- **Owned layout**: `<prefix>/<id>/<service>/.server` and `<prefix>/<id>/<service>/.client`, for endpoints that already hold a grant for everything under `<prefix>/<id>`.
- An acceptor advertises its server namespace plus one more segment, its **incarnation**: 64 random bits (16 hex characters), chosen afresh whenever it starts without the replay state of its previous run.
- The leading `.` hides the role namespaces from listings of `<prefix>`: on MOQT with [[moq-hidden]], on moq-lite versions that have hidden paths (lite-07). Without those, they are listed like any other namespace. To find a peer, an endpoint must ask for a prefix that includes the role segment, or opt in to hidden namespaces.
- Endpoints advertise lazily: the client namespace on the first dial, the server namespace when accepting starts.

## Handshake

Both halves use the same **unlisted** track name (served when requested by name, never in a track listing or catalog):

`<protocol>/<dialer>/<acceptor>/<incarnation>/<session>`

`<session>` is `<timestamp>-<random>`: the dialer's wall-clock seconds (hex) and 128 random bits.

1. **Dial.** Dialer A waits for acceptor B's incarnation I, starts serving track T in its client namespace, and subscribes to T under `.server/B/I`.
2. **Validate.** B checks the name (its own ID and current incarnation, a different dialer), the protocol, and replay admission. Failures get DOES_NOT_EXIST / NOT_FOUND, NOT_SUPPORTED, or a non-retryable application error.
3. **Callback.** To accept, B subscribes to T in A's client namespace. B should wait for that namespace to appear while A's subscription stays open, since the two can race across relays.
4. **Confirm.** A answers only while its dial of T is active. B then knows that whoever holds publish rights for A's client namespace really dialed it, and starts serving its own half.
5. **Open.** Each side writes its own track and reads the peer's.

Both subscriptions start at the earliest object (Start = None on moq-lite), so either side can answer an empty track without a placeholder Group. A rejected or reset session uses an error code that relays do not retry, because a retried SUBSCRIBE would look like a new dial.

## Replay protection

Relays may retry a subscription after a hop failure. An acceptor that had already closed its half could then accept the same session twice and replay buffered bytes into a new connection. An acceptor accepts each session at most once, with bounded memory:

- reject dials whose timestamp is more than `DIAL_AGE` (e.g. 60–120 s) from now;
- atomically check freshness, floor and capacity, and insert the track name into an accepted set before the callback;
- evict entries older than `DIAL_AGE` and keep a monotonic floor (the largest evicted timestamp), so stepping the clock back cannot revive a forgotten session;
- cap the set and reject new dials while it is full;
- tie the set to one incarnation, so a dial retried toward a previous run is unroutable or rejected.

Naming both dialer and acceptor in the track name stops an acceptor from replaying a dial to a third endpoint.

## `stream`: TCP over MoQ

- Both sides subscribe reliably from the start of the track, with no age-based expiry.
- Each half carries one long-lived Group, or **rolling Groups** (a new consecutive Group ID every N bytes, e.g. 1 MiB) to pass relays with per-Group size caps. The first Group ID should be random. Readers read Groups in ascending order.
- Each write is one Frame; writes above `MAX_FRAME` (64 KiB suggested) are split.
- Every Group ends with an empty Frame as its **end marker**, because a Group stream's own end cannot always tell a whole Group from a relay's partial copy. A Group without its marker, or a skipped Group, is a connection reset.
- **FIN**: write the end marker, end the Group, finish the Track cleanly. The peer reports EOF only after a clean Track end and every Group read through its marker.
- **RST**: abort the write Track with a non-retryable error (moq-lite codes 0x40 and up; MOQT REQUEST_ERROR with Retry Interval 0). An error on either half resets the whole stream.

## Flow control

Media relays cache Groups to decouple fast publishers from slow viewers. A byte stream needs lossless end-to-end backpressure with bounded memory per hop. The draft asks for no wire change; instead:

- each relay **paces** upstream reads against its fastest active reader, stopping once one window is buffered ahead, and limits the QUIC connection credit held by paused streams. Backpressure then propagates hop by hop to the sender. The stream is lossless only across hops that pace this way;
- relays SHOULD drop frames all readers have consumed when mid-Group joins are not needed, keeping a flow-control window (1–4 MiB) instead of a full media Group (e.g. 32 MiB for 4K);
- byte-stream tracks MUST NOT set a time-based cache expiry (Publisher Max Age on moq-lite, MAX_CACHE_DURATION on MOQT);
- a writer treats the loss of all subscribers on its track as a reset, so a dead reader cannot block it forever.

## Security

Hidden namespaces give no confidentiality or access control; relays apply the same authorization. The callback proves the dialer holds publish rights for its client namespace. The 128-bit random part of the session name keeps off-path peers from guessing it. Relays see plaintext payloads, so applications that do not trust them must authenticate and encrypt end to end inside the session (e.g. TLS or Noise over a `stream`). Acceptors should bound pending dials and rate-limit handshakes. No IANA requests.

# Compared with the Dec-02 repo text

The wiki described the source on 2026-12-02 as "point-to-point client/server sessions, including a TCP-like byte stream, from pairs of hidden tracks under `.server` and `.client` namespaces, with no wire extension." The -00 text matches that, with two precisions: the *namespaces* are hidden, while the session *tracks* are unlisted; and hiding on MOQT depends on the separate [[moq-hidden]] extension, without which sockets still work but their namespaces appear in listings. The submission edit ([#11191](https://github.com/moq-dev/moq/pull/11191), Dec-08) removed a mandatory empty first Group that conflicted with moq-lite-07 and the end marker, and fixed message names, error codes and the cache-expiry wording.

# Relationship to other work

- **[[moq-hidden]]**: supplies the hiding of `.server` / `.client` on MOQT (informative reference).
- **[[moq-lite]]**: lite-07 provides hidden paths natively, and its timestamp-addressed Groups are why the draft defines "Group ID" per version (socket tracks use Timescale 0, so starts are plain numbers).
- **[[moq-transport]]**: used as is; the draft adds no messages or parameters.
- **[[relays]]**: the pacing and cache-footprint advice applies to any relay that wants to carry byte streams without loss.

# Implementation status

There is **no socket implementation in [[moq-dev|moq-dev/moq]] today**. The code existed on `main` for about two weeks in November and was never released:

- [#7677](https://github.com/moq-dev/moq/pull/7677) (Nov-04) added socket endpoints with `tcp` and `track` sessions; [#8115](https://github.com/moq-dev/moq/pull/8115) (Nov-07) split them into servers and clients. The MoQ Boy and CARLA demos used them ([#8008](https://github.com/moq-dev/moq/pull/8008), [#8011](https://github.com/moq-dev/moq/pull/8011)).
- [#8772](https://github.com/moq-dev/moq/pull/8772) (Nov-15) removed the `tcp` sessions: "a reliable byte pipe over MoQ" was judged not something a live-media platform needs, and moved downstream.
- [#9029](https://github.com/moq-dev/moq/pull/9029) (Nov-17) removed the remaining socket endpoints from every package and handed them to Kixel (`kixel-ai/kixel.ai`, not public). moq-net kept public helpers for it, such as `reserve_unlisted_track`.
- [#9817](https://github.com/moq-dev/moq/pull/9817) (Dec-02, spec text only) added the draft. Its scope was narrowed in review; a datagram (UDP) mapping and reverse-track credit were dropped.

The draft defines only the `stream` (TCP) protocol, which is the one moq-dev removed; the `track` sessions it kept until the move are not in the draft. Downstream use shows up in moq-dev relay work: [#10473](https://github.com/moq-dev/moq/pull/10473) (Dec-03) added an `exclude_hidden` grant field after kixel.ai found that a device's socket at `robot/<id>/cam/.server` (the owned layout) could be claimed by any local client allowed to publish under `robot/<id>`.

# Open questions

- **Lossless only with pacing relays.** A byte stream is lossless only if every hop paces upstream reads and keeps unread bytes. A relay that reads ahead into a large buffer and evicts breaks it; rolling Groups help with size caps but not with eviction.
- **Retries.** The design relies on relays honoring the non-retryable error codes; the acceptor's replay state is the backstop when they do not.
- **Clock dependence.** Replay protection needs the dialer's clock within `DIAL_AGE` of the acceptor's.
- **No running code in the main repo.** The only known implementation is downstream and not public.

# Related

- [[moq-hidden]], [[moq-namespace-count]], [[moq-lite]], [[moq-transport]], [[relays]]
- Sibling Curley drafts: [[moq-hang]], [[moq-cluster]], [[moq-solicit]], [[moq-timestamp]]
- [[luke-curley]], [[moq-dev]], [[discussions-2026-12]]
