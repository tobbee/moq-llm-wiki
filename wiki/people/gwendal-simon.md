---
title: "Gwendal Simon"
tags: [person, synamedia, quortex, author, switching]
date: 2026-08-22
last_updated: 2026-12-03
status: current
---

**Organization**: Quortex (Synamedia)
**Role**: Co-driver of the SWITCH / track-switching design; [[moq-msfts|MSFTS]] author

# Contributions

- One of the two principals (with [[will-law|Will Law]]) behind the **SWITCH / DTS** track-switching design that became **[[switch-abr|SSTS]]** — *Sender-Side Track Switching* — after the June-22 interim renamed it.
- Raised the **per-switching-set DDoS-protection concerns** on the DTS [PR #1638](https://github.com/moq-wg/moq-transport/pull/1638) (concurrent-track and throughput limits). The June-22 interim resolved to **remove** those negotiation properties and rely on authorization tokens plus existing relay protections instead.
- Author of **[[moq-msfts]]** (`draft-gregoire-moq-msfts-00`) — MPEG-2 Transport Stream packaging for [[moq-msf|MSF]] (`m2ts`).
- Author, with [[steven-riedl|Steven Riedl]], of **[[moq-redundant-publishers]]** (`draft-simon-moq-redundant-publishers-00`, 2026-12-03): a Mandatory Track Property that lets redundant encoders publish the same Track, with relays delivering each Group from one of them. It was the concrete example that kept Mandatory Track Properties in [[moq-transport|MOQT]] at the Nov-30 interim.
- Presented SWITCH issues at the London interim (June 12).

# Related

- [[switch-abr]], [[moq-msfts]], [[moq-redundant-publishers]], [[will-law]], [[moq-transport]]
