# LoRa Alliance & Protocol Versions

*WAN · Book §4.1.1–4.1.2 · [p.37][b37] · 🎯 Core*

> **In one sentence:** The **LoRa Alliance**, a non-profit created in **2015**, specifies LoRaWAN; the industry runs the **1.0.x** line (1.0.0 → **1.0.4**), while **1.1** (2017, better security and roaming) came early but was slow to be adopted — and this book deals with **1.0.x**.

## The LoRa Alliance ([p.37][b37])
- **Non-profit**, founded **2015**, to develop the **LoRaWAN technology and ecosystem**.
- Members: global companies invested in its growth; **any organization can apply** (Savoie Mont Blanc University: member since 2021).
- One of its main roles: **specify and evolve** the LoRaWAN standard; all versions are on its **Resource Hub**.

## Version history ([p.37][b37])

| Version | Date | What changed |
|---|---|---|
| **1.0.0** | Jan 2015 | initial specification |
| **1.0.1** | Feb 2016 | new frequency plans for **China** and **Australia**; minor corrections |
| **1.0.2** | Jul 2016 | physical layer moved to a separate document, the **Regional Parameters**; **first stable** release |
| **1.1** | Oct 2017 | **security & roaming**: new **root keys and session keys**, new **frame counters**, new **MAC commands**; **JoinEUI replaces AppEUI**; class B/C clarified |
| **1.0.3** | Jul 2018 | = 1.0.2 + the **class B** section of 1.1 |
| **1.0.4** | Oct 2020 | **AppEUI → JoinEUI**; many clarifications; **last 1.0.x** |

- 1.1 was published early but **not yet adopted** by the industry; the Alliance kept clarifying 1.0.x with 1.0.3 and 1.0.4.
- **Unless stated otherwise, the book deals with 1.0.x.**
- Registering a device asks for its **LoRaWAN version**; when unsure for a basic test, **1.0.0 is safe** ([p.78][b78]).

## ⚠️ Traps
- **1.1 is older than 1.0.3 and 1.0.4** — version numbers are not chronological.
- **AppEUI and JoinEUI** are the same 8-byte field; the name changed (1.1, then 1.0.4) because it identifies a **Join Server** ([OTAA](../Security_Activation/OTAA_Join.md)).

## 🚀 Beyond the book
- The Alliance now names documents **TS** (technical specifications) and **RP** (recommendations): e.g. **TS001-1.0.4** (LoRaWAN L2 1.0.4), **RP002-1.0.x** (Regional Parameters), **TS002** (Backend Interfaces: NS ↔ JS ↔ AS), **TS003–TS006** (application-layer packages for FUOTA), **TS011** (**Relay**), **TS013** (Payload Codec API).
- Since the book, the main network servers (The Things Stack, ChirpStack) also support **LoRaWAN 1.1** devices, whose key hierarchy is in [SEC — beyond the book](../Security_Activation/Session_Keys.md).
- The Alliance runs a **LoRaWAN Certified** program for devices (the book mentions "if the end-device is LoRaWAN certified", [p.112][b112]).

## 🔗 Links
- → [Regional Parameters](./Regional_Parameters.md) · [LoRa vs LoRaWAN](./LoRa_vs_LoRaWAN.md)

<!-- refs:start -->

[b37]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=37 "Book, PDF p.37"
[b78]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=78 "Book, PDF p.78"
[b112]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=112 "Book, PDF p.112"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › The standard and its documents · sheet 3/13  
⬅️ [WAN Glossary](WAN_Glossary.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [Regional Parameters](Regional_Parameters.md)
<!-- nav:end -->
