# Protocol Layers & Encapsulation

*FRAME · Book §6.1 · [p.79][b79] · 🎯 Core*

> **In one sentence:** LoRaWAN stacks **three layers** — **LoRa PHY** (the modulation), **LoRa MAC** (authentication, encryption, acknowledgment, administration) and the **application** (user data) — and each layer **encapsulates** the one above, adding **13 bytes** of MAC overhead around the user data.

## The three layers (Figure 90 · [p.79][b79])

| OSI-like layer | LoRaWAN name | Adds |
|---|---|---|
| Application | **Application** | the raw **user data** (+ standard services: multicast, fragmentation, clock sync, firmware) |
| MAC | **LoRa MAC** | **device authentication, data encryption, acknowledgment, network administration…** |
| Physical | **LoRa PHY** | the **modulation** that carries the bits from one point to another |

## Encapsulation (Figure 91 · [p.79][b79])
```
 Application   user data (N bytes) ──encrypted with AppSKey──► Frame Payload (N bytes)
 MAC layer     | MAC Header 1 | DevAddr 4 | FCtrl 1 | FCnt 2 | FOpts 0–15 | FPort 1 | Frame Payload N | MIC 4 |
                               └──────────────────── MAC Payload (M bytes) ─────────────────┘
 PHY layer     | Preamble | Header + Header CRC (20 bits) | PHY Payload (P bytes) | CRC 2 bytes |
```
- **P = 1 (MHDR) + M + 4 (MIC)** and **M = 7 + FOpts + 1 + N** → without FOpts, **P = N + 13**: the "**13-byte LoRaWAN header**" used in the Time-on-Air examples ([Throughput chain](../LoRa_PHY/Throughput_Chain.md)).

## ⚠️ Traps
- The **gateway** only handles the **PHY** layer (it extracts the PHY payload); the MAC layer is processed by the **NS**, the application payload by the **AS**.
- Encryption happens at the **application → MAC** boundary (FRMPayload); the MIC is added at the MAC layer.

## 🔗 Links
- → [Application layer & FUOTA](./Application_Layer.md) · [MAC layer fields](./MAC_Layer_Fields.md) · [PHY layer](./PHY_Layer.md) · related: [LoRa vs LoRaWAN](../LoRaWAN_MAC/LoRa_vs_LoRaWAN.md)

<!-- refs:start -->

[b79]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=79 "Book, PDF p.79"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › Three layers · sheet 3/9  
⬅️ [FRAME Glossary](FRAME_Glossary.md) · 🗺️ [FRAME Overview](FRAME_Overview.md) · ➡️ [Application layer & FUOTA ports](Application_Layer.md)
<!-- nav:end -->
