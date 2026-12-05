---
title: "MOQT Mapping for Multimodal AI Token Streams (moq-mlm-token-streams)"
tags: [draft, individual, ai, tokens, embeddings, datagrams, priority]
date: 2026-12-05
last_updated: 2026-12-05
status: current
draft_version: "00"
ietf_url: "https://datatracker.ietf.org/doc/draft-mekuria-moq-moqt-mlm-token-streams/"
---

**draft-mekuria-moq-moqt-mlm-token-streams-00** | Individual submission (Standards Track) | **-00 posted 2026-12-04** | 17 pages | expires 2027-06-07 | [Datatracker](https://datatracker.ietf.org/doc/draft-mekuria-moq-moqt-mlm-token-streams/)

# Author
- Rufael Mekuria, editor (Huawei)

# Abstract

Distributed multimodal AI applications increasingly send the tokens a model consumes instead of raw media. For example, a device runs the vision encoder of a vision-language model and sends the resulting tokens to a language model in the cloud. The draft maps such flows, **discrete tokens** and **continuous embeddings**, onto [[moq-transport|MOQT]] tracks, groups and objects, and sets rules for priority, delivery mode and end-of-group signaling. It targets draft-ietf-moq-transport-23.

It is the MOQT binding in a family by the same author: a framework draft (`draft-mekuria-multimodal-ai-token-transport`), an RTP payload format (`draft-mekuria-avtcore-rtp-payload-mlm-tokens`) and an HTTP media type (`draft-mekuria-httpbis-http-mlm-tokens`). All bindings share one payload unit, so a unit can move between transports without re-encoding.

# Key Technical Details

- **Track naming**: namespace `mlm / <pipeline-id> / <session-id>`, with one track per modality and representation: `audio`, `image`, `video` for discrete tokens and `<modality>-emb` for embeddings. Layers may be separate tracks (`audio/L0`, `audio/L1`). A relay can act on the name without parsing payloads.
- **Groups and objects**: one Group per token group (typically one frame or image) and one **AI Data Unit (ADU)** per Object. An ADU batches many elements, so the object rate follows the frame rate, not the token rate. A group that does not depend on earlier groups is marked independently decodable, and late subscribers start there.
- **Delivery mode**: loss-tolerant, deadline-bound data (real-time perception) goes in **datagrams**. Data that needs every token (image tokens for reconstruction, generated text) and elements larger than a datagram go on **subgroup streams**. One group may mix both.
- **Priority**: each ADU has an importance value PRI (1 highest to 15 lowest, 0 unspecified). Publisher Priority is a per-track base plus PRI, so relays drop the least important tokens first. Objects with different PRI go in different subgroups or datagrams.
- **Loss**: every object is self-describing (it lists element positions when only part of a group is sent), so a lost object removes only its own tokens. Subscribers conceal missing discrete tokens and use the embeddings that arrived.
- **End of group**: the END_OF_GROUP flag or End of Group status tells a subscriber that the remaining objects will never come, for example when the publisher cuts a group short because the rate dropped. The subscriber releases the group to the model after a reordering window or at its deadline.
- **Configuration**: defaults are 16-bit tokens and bf16 embeddings. Model and codebook configuration is opaque: shared by construction (the mandatory default), referenced by an ID, or distributed on a separate application track. Parameters that need agreement are set out of band.
- **Payload**: the ADU has an 8-octet fixed header (version, representation type, modality, layer, flags, PRI, element count, sequence start) and optional codebook ID, group identifier and position list.
- **Relays** forward by MOQT priority and never modify or need to parse payloads. No IANA actions.

# Left for further study

A MOQT catalog (or track properties) for the parameters, an explicit media clock or per-group timestamp, rate-adaptation mechanisms, and the mapping of token groups to 3GPP PDU Sets.

# Notes

- The end-of-group text uses the draft-23 wire: the END_OF_GROUP bit in the Subgroup Header. The editor's copy of [[moq-transport]] moved that bit to per-Object flags on 2026-12-03 ([#2067](https://github.com/moq-wg/moq-transport/pull/2067)), so this section will need an update for draft-24.
- It is the second AI-oriented MoQ profile on the datatracker after [[moq-live-agent-interaction]], which maps agent turns to Groups and text tokens to Objects. This draft works one level lower, on model-internal tokens and embeddings.
- No catalog and no timestamps means it does not yet connect to [[moq-msf|MSF]] or [[moq-loc|LOC]].

# Related

- [[moq-transport]], [[moq-live-agent-interaction]], [[discussions-2026-12]]
