# Subject 4 — LoRaWAN Architecture & MAC (Overview & Study Guide)

*Source: Book Ch. 4 "The LoRaWAN protocol" — §4.1–4.3, §4.6–4.8 ([p.37–49][b37], [p.59–71][b59]). Security and activation (§4.2.3–4.2.9, §4.4–4.5) are in [Subject 5 — SEC](../Security_Activation/SEC_Overview.md) · p. = PDF page*

> **One sentence:** LoRaWAN, specified by the **LoRa Alliance** (versions **1.0.x** and **1.1**, plus **Regional Parameters**), builds a **star-of-stars network** on top of LoRa — **end-devices** → **gateways** that forward everything → a **Network Server** that deduplicates, authenticates and manages the radio (MAC commands, **ADR**, channels) → an **Application Server** → the user — and organizes downlink with **classes A, B, C**, **confirmed/unconfirmed** frames, and data rates **DR0–DR6** on the **EU868** channel plan.

## The storyline

```
 LoRa ALLIANCE (2015, non-profit) → LoRaWAN spec 1.0.0 (2015) … 1.0.4 (2020) · 1.1 (2017)
   + REGIONAL PARAMETERS (separate since 1.0.2): frequencies, DR, power, payload per region
 LoRa = modulation + PHY frame  ≠  LoRaWAN = architecture + secure MAC frame, device → server
 ARCHITECTURE: devices ─LoRa─► gateways ─IP─► Network Server ─► Application Server ─► IoT platform ─► user
   gateways: all channels & SFs at once, 64-bit EUI, forward to the configured NS
   NS: removes duplicates, checks MIC (NwkSKey) · AS: decrypts (AppSKey) · NS+AS = "LoRaWAN server"
 CLASSES (downlink vs power):
   A (all): uplink then RX1 (1 s, same channel/SF) and RX2 (2 s, fixed) — one downlink max
   B (beacon): + scheduled slots synchronized by gateway beacons
   C (continuous): listens all the time (RX2 parameters) — most power
   downlink goes through the gateway that heard the LAST uplink (best RSSI)
 FRAME TYPES: unconfirmed / confirmed, up and down · ACK flag · FPending · keep downlinks rare
 MAC COMMANDS (CID 0x02–0x0D): network management, invisible to the application
 DATA RATE: DR0 (SF12) … DR5 (SF7), DR6 (SF7/250 kHz)
   ADR: NS averages RSSI/SNR/losses → LinkADRReq (piggybacked) → LinkADRAns · ADRAckReq · NbTrans
 CHANNELS (EU868, 863–870 MHz): 868.1/.3/.5 mandatory · 867.1–867.9 via CFList · RX2 869.525 MHz
 POWER vs RANGE: lower PT or SF saves energy but costs range → adjust with margin, or use ADR
```

## Table of contents

| Section | Sheets |
|---|---|
| **Standard & documents** | [LoRa Alliance & versions](./Alliance_Versions.md) · [Regional Parameters](./Regional_Parameters.md) · [LoRa vs LoRaWAN](./LoRa_vs_LoRaWAN.md) |
| **Architecture** | [End-devices, gateways, NS, AS, IoT platform](./Network_Architecture.md) |
| **Classes & downlink** | [Classes A, B, C](./Device_Classes.md) · [Confirmed & unconfirmed frames](./Confirmed_Frames.md) |
| **Network management** | [MAC commands](./MAC_Commands.md) · [Data Rate & ADR](./Data_Rates_ADR.md) · [Channels & frequency plans](./Channels_Frequency_Plans.md) · [Power, SF & range](./Power_Range_Tradeoff.md) |
| **Practice** | [WAN exercises](./Self_Test/WAN_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/WAN-SelfTest-Questions.md) |

## Key tables

| Class | Receive windows | Reachability | Power |
|---|---|---|---|
| **A** (All) | RX1 = 1 s after uplink (uplink channel/SF/BW) · RX2 = 2 s (fixed, configurable) | only right after an uplink | lowest |
| **B** (Beacon) | A + scheduled slots, synchronized by gateway **beacons** | regularly, without transmitting | medium |
| **C** (Continuous) | A + RX open all the time (RX2 settings) | always | highest |

| DR (EU868) | DR0 | DR1 | DR2 | DR3 | DR4 | DR5 | DR6 |
|---|---|---|---|---|---|---|---|
| SF / BW (kHz) | 12/125 | 11/125 | 10/125 | 9/125 | 8/125 | 7/125 | 7/250 |
| Max FRMPayload N (bytes) | 51 | 51 | 51 | 115 | 242 | 242 | 242 |

## Take-home messages
1. The **specification** (classes, frames, MAC commands, activation) and the **Regional Parameters** (frequencies, DR, power, payload) are **separate documents** ([p.38][b38]).
2. **LoRa** is the modulation; **LoRaWAN** is the network protocol and architecture on top ([p.38][b38]).
3. A device belongs to **no particular gateway**: every gateway in range forwards its frames; the **NS removes duplicates** ([p.39–40][b39]).
4. **All devices are class A**; B and C **extend** A ([p.46–48][b46]).
5. A device that **never transmitted** cannot be reached, whatever its class ([p.49][b49]).
6. **MAC commands** belong to the LoRaWAN stack and **never reach the application** ([p.63–64][b63]).
7. **ADR** is decided **by the Network Server**; the algorithm is **not** in the specification ([p.65][b65]).
8. Every EU868 device knows **868.1, 868.3, 868.5 MHz**; other channels come from the **Join-Accept CFList** ([p.70][b70]).

## ⚠️ Traps
- "**LoRaWAN server**" (NS + AS) is the **book's** term, not a LoRa Alliance term.
- **RX1 uses the uplink's channel and SF**; **RX2 uses fixed parameters**.
- If a downlink arrives in RX1, **RX2 is not opened**; the server uses RX1 **or** RX2, never both.
- **DR numbers go the opposite way to SF**: DR0 = SF12 (slowest), DR5 = SF7.
- The ADR **flag** is set by the **device**; the ADR **decision** is taken by the **network**.
- Downlink capacity is **limited**: confirmed traffic should be the exception.

## 🚀 For advanced users
- Class B: beacons every **128 s**; ping-slot period $2^k$ s (k = 0…7); EU868 beacons on **869.525 MHz, DR3**.
- Device-side ADR back-off: **ADR_ACK_LIMIT = 64**, **ADR_ACK_DELAY = 32** uplinks (EU868 defaults).
- The Regional Parameters' **default RX2 is DR0 (SF12)** in EU868; TTN uses **DR3 (SF9)** and announces it in DLSettings → see [Channels](./Channels_Frequency_Plans.md).
- LoRaWAN 1.1 splits the downlink counter into **NFCntDown** (MAC) and **AFCntDown** (application) — the "NFCnt" in the book's Actility captures is the downlink frame counter.

## 🔗 Neighbours
← [LORA Overview](../LoRa_PHY/LORA_Overview.md) · → [SEC Overview](../Security_Activation/SEC_Overview.md) · [Formula sheet](../Formula_Sheet.md)

<!-- refs:start -->

[b37]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=37 "Book, PDF p.37"
[b38]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=38 "Book, PDF p.38"
[b39]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=39 "Book, PDF p.39"
[b46]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=46 "Book, PDF p.46"
[b49]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=49 "Book, PDF p.49"
[b59]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=59 "Book, PDF p.59"
[b63]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=63 "Book, PDF p.63"
[b65]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=65 "Book, PDF p.65"
[b70]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=70 "Book, PDF p.70"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › 📖 Study guide · sheet 1/13  
⬅️ [LORA exercises](../LoRa_PHY/Self_Test/LORA_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [WAN Glossary](WAN_Glossary.md)
<!-- nav:end -->
