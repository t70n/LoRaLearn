# MAC Layer Fields

*FRAME · Book §6.1.2 · [p.80–81][b80] · 🎯 Core*

> **In one sentence:** The LoRa MAC frame — "the **heart** of LoRaWAN" — is `MHDR | DevAddr | FCtrl | FCnt | FOpts | FPort | FRMPayload | MIC`: a message type, an address, control flags, a counter, optional MAC commands, a port, the **encrypted** data and a 4-byte **integrity code**; how much data fits depends on the **data rate** (51 to 242 bytes).

## The fields (Figure 93 · [p.81][b81])

| Field | Size | Role |
|---|---|---|
| **MAC Header (MHDR)** | 1 byte | **type of message**: Join-Request, Join-Accept, data up, data down, confirmed, unconfirmed… |
| **Device Address (DevAddr)** | 4 bytes | the **device address** |
| **Frame Control (FCtrl)** | 1 byte | **ADR**, **acknowledgment**, and the **length of FOpts** |
| **Frame Counter (FCnt)** | 2 bytes | frame counter ([replay protection](../Security_Activation/Replay_Frame_Counters.md)) |
| **Frame Options (FOpts)** | 0–15 bytes | carries **MAC commands** |
| **Frame Port (FPort)** | 1 byte | the **application port** |
| **Frame Payload (FRMPayload)** | N bytes | the **encrypted user data** |
| **MIC** | 4 bytes | lets the **NS authenticate** the message |

DevAddr + FCtrl + FCnt + FOpts = **frame header (FHDR)**; FHDR + FPort + FRMPayload = **MAC payload (M bytes)**.

## Maximum payload per data rate, EU868 (Table 23 · [p.81][b81])

| DR | SF / BW | Max **N** (FRMPayload) |
|---|---|---|
| DR0 | SF12 / 125 kHz | 51 bytes |
| DR1 | SF11 / 125 kHz | 51 bytes |
| DR2 | SF10 / 125 kHz | 51 bytes |
| DR3 | SF9 / 125 kHz | 115 bytes |
| DR4 | SF8 / 125 kHz | 242 bytes |
| DR5 | SF7 / 125 kHz | 242 bytes |
| DR6 | SF7 / 250 kHz | 242 bytes |

## ⚠️ Traps
- The table gives **N**, the maximum **FRMPayload** (application data); the MAC payload is **M = N + 8** (59 / 123 / 250 bytes) when FOpts is empty.
- The limit is **per DR**: a 60-byte payload is impossible at DR0–DR2.
- **FOpts** bytes eat into the room left for the user data.

## 🚀 Beyond the book — bit level
- **MHDR** = MType (3 bits) \| RFU (3) \| Major (2). MType: 000 Join-Request (**0x00**) · 001 Join-Accept (**0x20**) · 010 Unconfirmed Data Up (**0x40**) · 011 Unconfirmed Data Down (**0x60**) · 100 Confirmed Data Up (**0x80**) · 101 Confirmed Data Down (**0xA0**) · 110 RFU / Rejoin (1.1) · 111 Proprietary (**0xE0**).
- **FCtrl (uplink)** = ADR (bit 7) \| ADRACKReq (6) \| ACK (5) \| ClassB (4) \| FOptsLen (3–0). **FCtrl (downlink)** = ADR \| RFU \| ACK \| **FPending** (4) \| FOptsLen.
- **FCnt** carries the **16 low bits** of a 32-bit counter. Multi-byte fields are **little-endian** on air.
- **FPort** is omitted when there is no FRMPayload; **FPort 0** = MAC commands in the (NwkSKey-encrypted) payload.
- Example: LinkADRReq piggybacked in FOpts = `03 51 FF 00 01` (CID 03 · DR5/TXPower 1 · ChMask 0x00FF · NbTrans 1) — the "Mac (hex): 0351ff0001" of the book's Figure 80.

## 🔗 Links
- ← [Application layer](./Application_Layer.md) · → [PHY layer](./PHY_Layer.md) · [Decoding walkthrough](./Decoding_Walkthrough.md) · [MAC commands](../LoRaWAN_MAC/MAC_Commands.md)

<!-- refs:start -->

[b80]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=80 "Book, PDF p.80"
[b81]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=81 "Book, PDF p.81"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › Three layers · sheet 5/9  
⬅️ [Application layer & FUOTA ports](Application_Layer.md) · 🗺️ [FRAME Overview](FRAME_Overview.md) · ➡️ [PHY layer](PHY_Layer.md)
<!-- nav:end -->
