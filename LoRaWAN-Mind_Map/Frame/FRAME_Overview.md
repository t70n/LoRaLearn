# Subject 6 — The LoRa / LoRaWAN Frame (Overview & Study Guide)

*Source: Book Ch. 6 "The LoRa / LoRaWAN frame" — §6.1 layers ([p.79–82][b79]), §6.3 IP frame analysis ([p.86–91][b86]). §6.2 (gateway ↔ Network Server, packet forwarders) is in [Subject 7 — LNS](../Networks_Servers/Packet_Forwarders.md) · p. = PDF page*

> **One sentence:** A LoRaWAN uplink is three nested layers — **encrypted user data** (application) inside a **MAC frame** `MHDR | DevAddr FCtrl FCnt FOpts | FPort | FRMPayload | MIC` (13 bytes of overhead) inside a **LoRa PHY frame** `preamble | header | PHY payload | CRC` — and once the gateway turns it into **Base64 inside JSON**, you can decode every field by hand: `QNMaASYABwAP1obuUHQ=` → DevAddr **26011AD3**, FCnt **7**, FPort **15**, encrypted **D6** → **01**.

## The byte map (Figure 91 · [p.79][b79])
```
 Application   user data (N bytes) ──AppSKey──► Frame Payload (N bytes)
 MAC layer     | MHDR 1 | DevAddr 4 | FCtrl 1 | FCnt 2 | FOpts 0–15 | FPort 1 | FRMPayload N | MIC 4 |
                        └────────── Frame Header (FHDR, 7–22) ─────────┘
                        └──────────────────── MAC Payload (M bytes) ─────────────────┘
 PHY layer     | Preamble | Header + header CRC (20 bits, optional) | PHY Payload (P bytes) | CRC 2 bytes |
                 P = 1 + M + 4 ;  with no FOpts: P = N + 13  ← the "13-byte LoRaWAN header"
```

## The storyline

```
 THREE LAYERS: Application (user data + services) / LoRa MAC (security, ACK, management) / LoRa PHY (modulation)
 APPLICATION: free format, encrypted with AppSKey · codecs · ports 200 multicast · 201 fragmentation
              · 202 clock sync · 203 firmware management → FUOTA
 MAC: MHDR (message type) · DevAddr · FCtrl (ADR, ACK, FOpts length) · FCnt · FOpts (MAC commands)
      · FPort · FRMPayload (encrypted) · MIC (NS authentication) · max N = 51 / 115 / 242 bytes by DR
 PHY: no sync needed → light: preamble 12.25 symbols · explicit header (size, CR, CRC flag) at CR 4/8 · CRC
 IP SIDE: gateway extracts PHY payload (Base64) + radio metadata (SF, BW, RSSI, SNR, ToA) → JSON
   JSON = name/value pairs (string, number, object, boolean)
   bases: binary ×1 · hex ×4 · BASE64 ×6 (printable) · ASCII ×8 (non-printable) → Base64 wins
 DECODE: Base64 → hex → MHDR | FHDR | FPort | FRMPayload | MIC → NS checks MIC → AS decrypts
```

## Table of contents

| Section | Sheets |
|---|---|
| **Three layers** | [Protocol layers](./Protocol_Layers.md) · [Application layer & FUOTA](./Application_Layer.md) · [MAC layer fields](./MAC_Layer_Fields.md) · [PHY layer](./PHY_Layer.md) |
| **On the IP side** | [JSON & Base64](./JSON_Base64.md) · [Decoding an uplink](./Decoding_Walkthrough.md) |
| **Practice** | [FRAME exercises](./Self_Test/FRAME_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/FRAME-SelfTest-Questions.md) |

## Take-home messages
1. **LoRa PHY** moves bits; **LoRa MAC** adds authentication, encryption, acknowledgment, network management; the **application** layer is (mostly) the raw user data ([p.79][b79]).
2. Each layer **encapsulates** the one above ([p.79][b79]).
3. The **FRMPayload is encrypted** (AppSKey); **headers are not** — anyone can read DevAddr, FCnt, FPort ([p.89][b89]).
4. The **maximum payload depends on the DR**: 51 bytes at DR0–DR2, 115 at DR3, 242 at DR4–DR6 ([p.81][b81]).
5. The PHY frame is **light** because LoRaWAN needs **no synchronization** between device and gateway ([p.81][b81]).
6. Gateways ship the PHY payload in **Base64**, the best compromise between compactness and printability ([p.87–88][b87]).

## ⚠️ Traps
- **MIC ≠ CRC**: the PHY CRC detects **transmission errors**; the MIC detects **forgery** (needs the NwkSKey).
- Multi-byte fields travel **little-endian**: on air DevAddr `D3 1A 01 26` is displayed **26011AD3**.
- The 51 / 115 / 242-byte limits are for the **FRMPayload** (N); the MAC payload is N + 8 (see [MAC layer](./MAC_Layer_Fields.md)).
- Base64 pads with **"="** so that the output is a **multiple of 4 characters**.

## 🚀 For advanced users
- MHDR = MType (3 bits) \| RFU (3) \| Major (2): **0x40** unconfirmed up, **0x80** confirmed up, **0x60/0xA0** unconfirmed/confirmed down, **0x00/0x20** join request/accept.
- FCtrl uplink = ADR \| ADRACKReq \| ACK \| ClassB \| FOptsLen(4); downlink = ADR \| RFU \| ACK \| FPending \| FOptsLen.
- FPort **0** = MAC commands only (encrypted with NwkSKey) · **1–223** application · **224** LoRaWAN test protocol.

## 🔗 Neighbours
← [SEC Overview](../Security_Activation/SEC_Overview.md) · → [LNS Overview](../Networks_Servers/LNS_Overview.md)

<!-- refs:start -->

[b79]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=79 "Book, PDF p.79"
[b81]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=81 "Book, PDF p.81"
[b86]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=86 "Book, PDF p.86"
[b87]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=87 "Book, PDF p.87"
[b89]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=89 "Book, PDF p.89"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › 📖 Study guide · sheet 1/9  
⬅️ [SEC exercises (incl. decrypting a real frame)](../Security_Activation/Self_Test/SEC_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [FRAME Glossary](FRAME_Glossary.md)
<!-- nav:end -->
