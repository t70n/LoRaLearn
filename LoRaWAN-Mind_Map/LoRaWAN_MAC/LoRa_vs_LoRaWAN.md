# LoRa vs LoRaWAN

*WAN · Book §4.1.4, Figure 31, §6.1 · [p.38][b38] · [p.40][b40] · 🎯 Core*

> **In one sentence:** **LoRa** is the **modulation** and the **physical frame** used between two radios; **LoRaWAN** is the **network standard** on top — architecture (devices, gateways, servers) plus a MAC frame format that lets a device **securely** deliver data to a server.

## Definitions ([p.38][b38])

| | **LoRa** | **LoRaWAN** |
|---|---|---|
| Layer | **physical** (LoRa PHY) | **MAC** and network (LoRa MAC) |
| Defines | the **modulation** (Chirp Spread Spectrum) and the **physical frame** (preamble, header, payload, CRC) | the **network architecture** (end-device, gateways, servers) and a **frame format** with addressing, authentication, encryption, acknowledgment, network management |
| Between | two LoRa devices, or a device and a gateway | the end-device and the **LoRaWAN server**, end to end |
| Owner | Semtech (proprietary modulation) | LoRa Alliance (open specification) |

"LoRaWAN is an **extension** of the LoRa protocol that gives the capabilities to **securely connect** the device to a server in order to provide data to the end user."

## Protocol stacks (Figure 31 · [p.40][b40])
```
 Device                 Gateway                       Network / Application Server
 Application            ─                             Application
 LoRaWAN                ─                             LoRaWAN
 LoRa MAC               ─                             LoRa MAC
 LoRa modulation  ⇄ LoRa modulation | IP  ⇄  Internet / IP
                  radio          (LoRa ⇄ Internet bridge)
```
- The gateway only bridges **LoRa ↔ IP**: it does not run the LoRaWAN layers → [Network architecture](./Network_Architecture.md).

## Seeing the difference in the book
- §3.4 sends a raw **LoRa** frame "HELLO" — no LoRaWAN header, no security ([Modulation](../LoRa_PHY/Modulation_Demodulation.md)).
- The replay-attack lab re-sends a stolen **LoRaWAN PHY payload inside a plain LoRa frame** — the gateway cannot tell the difference ([Replay attacks](../Security_Activation/Replay_Frame_Counters.md)).

## ⚠️ Traps
- "LoRa network" is loose talk: networks are **LoRaWAN**; LoRa is the radio.
- LoRa can also be used **without** LoRaWAN (point-to-point, mesh projects); LoRaWAN can (since recent Regional Parameters) also use **LR-FHSS** or **FSK** instead of LoRa on some data rates.

## 🔗 Links
- ← [Regional Parameters](./Regional_Parameters.md) · → [Network architecture](./Network_Architecture.md) · [Protocol layers](../Frame/Protocol_Layers.md)

<!-- refs:start -->

[b38]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=38 "Book, PDF p.38"
[b40]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=40 "Book, PDF p.40"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › The standard and its documents · sheet 5/13  
⬅️ [Regional Parameters](Regional_Parameters.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [End-devices, gateways, Network Server, Application Server, IoT platform](Network_Architecture.md)
<!-- nav:end -->
