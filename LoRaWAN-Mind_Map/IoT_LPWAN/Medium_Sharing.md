# Sharing the Medium: FDM · TDM · Spread Spectrum

*IOT · Book §1.2 · [p.12–13][b12] · 🎯 Core*

> **In one sentence:** All IoT protocols share **the air**; inside its band LoRa combines **three** sharing modes — **frequency channels (FDM)**, **intermittent transmission (TDM)** and **spread spectrum** (simultaneous transmissions on one channel).

## Why share?
The medium is the **air** (all IoT protocols are wireless). It must be shared so that devices **do not interfere**. First level: each use case gets a **frequency band** (e.g. FM radio **87.5–108 MHz** in Europe). Second level: **inside** the band, devices share in three ways.

## The three modes ([p.12–13][b12])

| Mode | Principle | In LoRa | Figure |
|---|---|---|---|
| **FDM** — Frequency Division Multiplexing | separate transmissions by **frequency channel** | the 868 MHz band is split into channels: **867.1, 867.3, 867.5, 867.7 … MHz** | Fig 3 |
| **TDM** — Time Division Multiplexing | transmit **intermittently**, leave the channel free for others | LoRa **does not allow continuous transmission**; devices are **not synchronized** → **collisions can occur** | — |
| **Spread spectrum** | transmit **at the same time, on the same channel**, with a **signal structure** (codes or symbols) that lets the receiver retrieve a signal **buried in the noise** | many devices on one channel (Fig 4: Dev 1–4 on 867.1 MHz…) thanks to **chirps** → **CSS** | Fig 4 |

- **The beauty of LoRa:** even if many end-devices use the **same channel**, they can all transmit **at the same time** ([p.13][b13]).
- Most spread-spectrum systems use **codes**; LoRa uses **symbols called chirps** → **Chirp Spread Spectrum (CSS)**. The concept is first validated with codes → [Spreading codes (CDMA)](./Spreading_Codes_CDMA.md); chirps → [CSS](../LoRa_PHY/Chirp_Spread_Spectrum.md).

## ⚠️ Traps
- **LoRa uses all three modes**, not just spread spectrum.
- LoRa's TDM is **not a schedule**: nothing coordinates who talks when. The regulatory **duty cycle** keeps each device quiet most of the time ([Duty cycle](../LoRa_PHY/Duty_Cycle_Fair_Use.md)).
- Spread spectrum **spreads** the signal over the whole channel **bandwidth** (e.g. 125 kHz).

## 🚀 Beyond the book
- Unsynchronized uplinks ≈ **pure ALOHA**: maximum theoretical channel use ≈ **18 %**, reached at moderate load; more traffic → more collisions. Shorter frames (lower SF via [ADR](../LoRaWAN_MAC/Data_Rates_ADR.md)) reduce collision probability.
- A gateway receiving on **8 channels × 6 SFs** at once uses FDM and SF separation simultaneously ([Network architecture](../LoRaWAN_MAC/Network_Architecture.md)).

## 🔗 Links
- ← [Free (ISM) bands](./ISM_Frequency_Bands.md) · → [Spreading codes (CDMA)](./Spreading_Codes_CDMA.md)

<!-- refs:start -->

[b12]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=12 "Book, PDF p.12"
[b13]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=13 "Book, PDF p.13"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › Sharing the medium · sheet 6/8  
⬅️ [Free (ISM) frequency bands](ISM_Frequency_Bands.md) · 🗺️ [IOT Overview](IOT_Overview.md) · ➡️ [Spreading codes (CDMA): worked example](Spreading_Codes_CDMA.md)
<!-- nav:end -->
