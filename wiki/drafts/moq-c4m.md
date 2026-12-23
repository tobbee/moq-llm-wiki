---
title: "Authorization scheme for MOQT using Common Access Tokens (C4M)"
tags: [draft, security, authentication, wg-document]
date: 2026-06-19
last_updated: 2026-12-23
status: current
draft_version: "02"
ietf_url: "https://datatracker.ietf.org/doc/draft-ietf-moq-c4m/"
---

> **2026-06-19**: **C4M lands its first WG revision — `draft-ietf-moq-c4m-01` published June 18, the first new moq-wg draft revision the wiki has tracked since transport-18 (May 12).** [[will-law|Will Law]] (Akamai), Chris Lemmons (Comcast), [[gwendal-simon|Gwendal Simon]] (Synamedia), and [[suhas-nandakumar|Suhas Nandakumar]] (Cisco) publish **-01** (expires 2026-12-20), the first revision since the document was adopted as a WG item (**c4m-00**, 2025-09-19) from the individual `draft-law-moq-cat4moqt`. C4M is the **Common Access Token (CAT)** authorization scheme for [[moq-transport|MOQT]] — the **complementary/alternative auth track to [[moq-privacy-pass|Privacy Pass]]**: where Privacy Pass is privacy-preserving (the relay learns minimal information about the subscriber), C4M is a **signed-bearer-token** scheme where the token itself carries the authorized action scopes and the relay enforces them at session setup and per-operation. The -01 revision lands while [[martin-duke|Martin Duke]]'s **AUTH design team** mailing-list thread (open since June 12) is actively coordinating the WG's auth workstream across C4M, Privacy Pass, and the generic-AUTH-challenge gap. WG milestone targets **requesting publication December 2026**. See [[moq-privacy-pass]], [[moq-transport]], [[discussions-2026-06]].

**draft-ietf-moq-c4m-02** | published 2026-11-02 | expires 2027-05-06 | [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-c4m/02/) — the first revision since June: DPoP folded in, claim versioning, connection-scoped replay (see *-02 changes*)
**draft-ietf-moq-c4m-01** | published 2026-06-18 | adopted from `draft-law-moq-cat4moqt`

# Authors
- [[will-law|Will Law]] (Akamai)
- Chris Lemmons (Comcast)
- [[gwendal-simon|Gwendal Simon]] (Synamedia)
- [[suhas-nandakumar|Suhas Nandakumar]] (Cisco)

# Abstract

> "A token-based authorization scheme for use with Media Over QUIC Transport."

C4M defines how a **Common Access Token (CAT)** — the CTA WAVE **CTA-5007-B** token format, built on the IETF **CBOR Web Token (CWT)** — is presented in a [[moq-transport|MOQT]] session and enforced by relays to control client access and constrain the operations a client may perform.

# Key Mechanisms

- **Token format**: a CAT (CTA-5007-B), i.e. a signed **CWT** (CBOR Web Token). Validation uses pre-shared secrets between the token issuer (the distribution/origin service) and the enforcing relays.
- **`moqt` claim**: arrays of **action scopes** specifying which MOQT operations are authorized (PUBLISH_NAMESPACE / SUBSCRIBE / PUBLISH / FETCH), each optionally constrained to a **namespace and track** by **exact, prefix, or suffix** matching.
- **`moqt-reval` claim**: revalidation intervals for **ongoing streams**, so a relay can require periodic re-checking of long-lived subscriptions/publications.
- **DPoP integration**: optional proof-of-possession binding — a `cnf` confirmation claim carrying a **JWK thumbprint** plus `catdpop` processing settings, so a stolen bearer token can't be replayed by an unbound client.
- **Presentation points**: clients provide the token at **connection establishment** and with subsequent MOQT actions; tokens may be **Base64-encoded when added to a URL**.
- **Relay enforcement**: validate the signature, check expiration and claims, match each requested action against the authorized scopes, and — when DPoP is present — verify the proof-of-possession signature and key binding.

# -02 changes (2026-11-02)

[[suhas-nandakumar|Suhas]] merged four long-open PRs into the [CAT-4-MOQT](https://github.com/moq-wg/CAT-4-MOQT) repo on deadline day and submitted -02 at 22:43 UTC:
- **DPoP folded into C4M** ([#53](https://github.com/moq-wg/CAT-4-MOQT/pull/53), open since Oct-1). The separate generic-dpop-proof dependency is dropped, at the Security AD's request. The DPoP section was rewritten around a native CBOR `actx` and a `kccs` key header with one validation list. Tokens bind to the key with **`ckt` (RFC 9679)**, and `jkt` stays optional.
- **`moqt` claim versioning** ([#48](https://github.com/moq-wg/CAT-4-MOQT/pull/48)): the claim becomes a map (`{0: scopes}`), and **unknown map keys make the claim set unacceptable**. Test vectors were regenerated with the corrected HMAC algorithm ID and COSE binary format ([#47](https://github.com/moq-wg/CAT-4-MOQT/pull/47)).
- **Connection-scoped replay semantics for non-DPoP tokens** ([#52](https://github.com/moq-wg/CAT-4-MOQT/pull/52)): `catreplay` binds on first use by `cti`. A relay **MUST NOT reject a token solely because it was used before** in the same connection, and must keep replay state through the `exp` leeway.
- References were updated to moq-transport-22 and composite-claims-03 ([#55](https://github.com/moq-wg/CAT-4-MOQT/pull/55)).

Suhas, Lemmons and Law have asked for 30 minutes at IETF 127 (20 to present, 10 to discuss).

# IETF 127 decisions (2026-11)

[IETF 127 minutes](https://datatracker.ietf.org/meeting/127/materials/minutes-127-moq-01):
- C4M will require support for **both** JSON Key Thumbprint (JKT) and COSE Key Thumbprint (CKT).
- A REQUEST_UPDATE that changes authorization parameters or broadens scope **must not be coalesced**.
- Tokens authorize actions regardless of connection direction ("directionless SETUP"), which simplifies relay-to-relay auth. URLs use Base64URL encoding.

# Section structure (-01)

Introduction · Token Format · DPoP Integration with CAT for MOQT · Adding a Token to a URL · Conventions and Definitions · Security Considerations · IANA Considerations · Normative References · Appendices (Test Vectors).

# Relationship to other auth work

- **[[moq-privacy-pass|Privacy Pass]]** — the other adopted MOQT auth scheme. Privacy Pass optimizes for **subscriber privacy** (relays learn minimal information); C4M optimizes for **scoped, signed, server-issued authorization** (the token names exactly what its bearer may do). The two are tracked together by the **AUTH design team**.
- **[[moq-transport]]** — the transport whose operations (PUBLISH_NAMESPACE / SUBSCRIBE / PUBLISH / FETCH) the C4M scopes authorize. The transport draft's own auth-token-lifecycle and challenge-carriage questions (e.g. EXPIRES, REQUEST_ERROR challenge payloads) feed the same workstream.
- **COSE Composite Token Claims ([`draft-lemmons-cose-composite-claims`](https://datatracker.ietf.org/doc/draft-lemmons-cose-composite-claims/)) is a dependency.** C4M leaves multi-token features to the token definition, and CAT implements them with logical (composite) claims. The COSE WG opened an adoption call that ends **2026-12-15**. On Dec-07 Chris Lemmons warned on Slack (`#moq`, `#moq-auth-design-team`) that the call had no support yet and the COSE chairs expect it to fail as it stands, which would leave a sizeable hole in flexible C4M tokens. He asked MoQ participants who support the work to say so on the COSE list.
- **[[moq-secure-objects]]** — complementary E2E object encryption (confidentiality), orthogonal to C4M's access control.
- **DPoP is being folded in (editors' copy, Oct 2026).** [[suhas-nandakumar|Suhas]]'s [CAT-4-MOQT PR #53](https://github.com/moq-wg/CAT-4-MOQT/pull/53) (opened 2026-10-01, +224/−251, not yet reviewed) *"folds generic-dpop-proof into this draft per Security AD guidance, scoping DPoP to MoQ-specific usage."* That would absorb the separate individual draft `draft-nandakumar-moq-generic-dpop-proof` into C4M. Separately, the AUTH design team moved to a dedicated Slack channel (`#moq-auth-design-team`, created 2026-09-30) to draft an **AUTH message** section for MOQT, starting in [[mike-english|Mike English]]'s `englishm/moq-transport` fork. "Chris", presumably co-author Chris Lemmons, offered a matching C4M PR to show how AUTH would be used. The design team has a slot on the Seattle agenda (Oct-15).
- **Seattle outcome of the AUTH design team (2026-10-15).** The team presented a deck that [[mike-english|Mike English]] built from its markdown draft. It proposed DPoP proofs carried on the MoQ actions themselves, with a challenge/proof exchange (SUBSCRIBE → AUTH challenge → AUTH proof → SUBSCRIBE_OK). The draft PRs behind it are in the `englishm/moq-transport` fork: [[aman-sharma|Aman Sharma]]'s abstract AUTH messages (#6), and Manu Gupta's hop-by-hop evaluation (#7), re-evaluation (#8) and 0-RTT replay protection (#11). [[cullen-jennings|Cullen Jennings]] pushed back beforehand: he wants credentials *bound to the message they authorize*, not a separate AUTH message. Chris Lemmons objected to the claim that relays need not enforce token expiry. **In the room, people preferred a separate auth message for SETUP** over reusing REQUEST_UPDATE. Aman Sharma will draft that PR, and Manu Gupta takes request-level auth via REQUEST_UPDATE. The design-team notes record *"OR semantics for SETUP and REQUEST"* and *"focus on last hop"*. (Source: `#moq-auth-design-team` Slack.)
- **First concrete AUTH text (2026-10-21).** [[aman-sharma|Aman Sharma]] opened [englishm/moq-transport#12](https://github.com/englishm/moq-transport/pull/12), *"Sketch authorization messages on SETUP streams"*. It carries the authorization messages on the unidirectional SETUP streams, as Seattle preferred. Manu Gupta (Oracle) said he will build his request-level work on top of it.
- **The SETUP sketch asks for the main repo (2026-12-21).** Since Nov-03 the sketch uses AUTH_EXCHANGE messages carrying reusable AUTH_PAYLOAD parameters for both starts and replies. Clients allocate even Authorization IDs and servers odd ones; every round of one exchange, including AUTH_OK or AUTH_ERROR, uses the same ID, and completed IDs are not reused. AUTH_PAYLOAD carries format-defined tokens, proofs, challenges, nonces and responses, and can also be used on requests; the existing AUTHORIZATION_TOKEN definitions are unchanged. Manu Gupta approved it on Dec-21, and Sharma asked in `#moq-auth-design-team` whether it is ready to become a PR on the main moq-transport repository.

# Related
- [[moq-privacy-pass]] - Privacy-preserving authentication via Privacy Pass tokens
- [[moq-transport]] - Transport layer being authorized
- [[moq-secure-objects]] - Complementary E2E encryption
- [[suhas-nandakumar]], [[will-law]], [[gwendal-simon]] - co-authors

# External Links
- [Datatracker](https://datatracker.ietf.org/doc/draft-ietf-moq-c4m/)
- [draft-ietf-moq-c4m-01 (HTML)](https://www.ietf.org/archive/id/draft-ietf-moq-c4m-01.html)
- [GitHub repo (moq-wg/CAT-4-MOQT)](https://github.com/moq-wg/CAT-4-MOQT)
- [CTA-5007 Common Access Token](https://cdn.cta.tech/cta/media/media/resources/standards/pdfs/cta-5007-final.pdf)
