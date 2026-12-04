# Regional Parameters

*WAN · Book §4.1.3 · [p.38][b38] · 🎯 Core*

> **In one sentence:** Each specification comes with a **companion document**, the **Regional Parameters**, which holds everything that depends on local radio regulations — **channel frequencies, data rates, output power, maximum payload size** — so regions can be added or changed **without touching the protocol**.

## Two documents, two jobs ([p.38][b38])

| **LoRaWAN specification** | **Regional Parameters** |
|---|---|
| end-device **classes** | **channel frequencies** |
| **message format**, **frame format** | **data rates** (DR ↔ SF/BW) |
| list of **MAC commands** | **output power** |
| **activation** modes (ABP, OTAA) | **maximum payload size** |
| … | per region: **EU868, EU433, US915**, … |

- Separating them lets the Alliance **add or modify regions without impacting** the specification.
- History: the physical layer section became this separate document with **version 1.0.2** ([p.37][b37]).
- Device registration asks for a **Regional Parameters version** and a **frequency plan** ([p.78][b78]).

## What this means for EU868 in the book
DR0–DR6 ([Data rates](./Data_Rates_ADR.md)) · 863–870 MHz channels ([Channels](./Channels_Frequency_Plans.md)) · 14 dBm max PT ([Link budget](../Radio/Link_Budget.md)) · payload 51/115/242 bytes ([MAC layer](../Frame/MAC_Layer_Fields.md)) · 1 % duty cycle ([Duty cycle](../LoRa_PHY/Duty_Cycle_Fair_Use.md)).

## ⚠️ Traps
- The **duty cycle**, **max power** and **channel plan** are **regional**, not universal LoRaWAN rules.
- A device must be configured with the **same frequency plan** as the network (and its gateways).

## 🚀 Beyond the book — a few regions at a glance

| Region | Band | Notable rules |
|---|---|---|
| **EU868** | 863–870 MHz | 3 default channels, up to 16 channels; **1 % / 0.1 % / 10 %** sub-bands; MaxEIRP 16 dBm |
| **US915** | 902–928 MHz | **64 + 8 uplink** channels, **8 downlink** (500 kHz); no duty cycle but **400 ms dwell time**; networks use one **sub-band of 8 channels** |
| **AU915** | 915–928 MHz | US915-like channel structure |
| **AS923** | 915–928 MHz (varies by country) | optional **dwell-time** limits (TXParamSetupReq) |
| **IN865 · KR920 · CN470 · RU864 · EU433** | national bands | KR920 uses listen-before-talk |
| **ISM2400** | 2.4 GHz worldwide | LoRa 2.4 GHz (SX1280) |

Regional Parameters versions (RP002-1.0.x) are numbered **independently** of the link-layer version: a 1.0.3 device can be paired with RP002-1.0.1, for example.

## 🔗 Links
- ← [Alliance & versions](./Alliance_Versions.md) · → [LoRa vs LoRaWAN](./LoRa_vs_LoRaWAN.md) · related: [ISM bands](../IoT_LPWAN/ISM_Frequency_Bands.md)

<!-- refs:start -->

[b37]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=37 "Book, PDF p.37"
[b38]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=38 "Book, PDF p.38"
[b78]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=78 "Book, PDF p.78"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › The standard and its documents · sheet 4/13  
⬅️ [LoRa Alliance & protocol versions](Alliance_Versions.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [LoRa vs LoRaWAN](LoRa_vs_LoRaWAN.md)
<!-- nav:end -->
