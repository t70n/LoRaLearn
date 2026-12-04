# Duty Cycle & Fair-Use Policies

*LORA · Book §3.2.6–3.2.7 · [p.30–31][b30] · 🎯 Core · 🧮 verified*

> **In one sentence:** In the European 868 MHz band a device may transmit **at most 1 % of the time in each sub-band** — after transmitting for 1 it must stay silent for 99 — and on top of that the **network** can impose its own limits (TTN: **30 s of uplink airtime and 10 downlinks per day**).

## The 1 % duty cycle (EU868 · [p.30][b30])
- European regulation: radio devices in the 868 MHz band transmit **no more than 1 % of the time**.
- "If an end-device transmits during 1, it must stay quiet for 99, regardless of the time unit."
- 🧮 SF7, ToA 46.3 ms → silent for 99 × 46.3 ms = **4.58 s**. SF12, 1,155.1 ms → **≈ 114 s**.
- Average user bit rate with 1 %: **1.73 bps** (SF7) and **0.07 bps** (SF12) ([Throughput chain](./Throughput_Chain.md)).

## Per sub-band, not per device ([p.31][b31])

| Sub-band | Duty cycle |
|---|---|
| 863.0 – 868.0 MHz | 1 % |
| 868.0 – 868.6 MHz | 1 % |

A device that just sent on **867.1 MHz** (863–868 sub-band) may immediately send again on **868.1 MHz** (868–868.6 sub-band).

## Network fair-use policies ([p.31][b31])
The duty cycle is a **band regulation**; the **LoRaWAN server** may add its own limits. The Things Network community edition:
> uplink airtime **30 seconds per day (24 h) per node** · **10 downlink messages per day per node** · not applicable on private networks.

🧮 30 s / 46.3 ms ≈ **647** frames/day at SF7 · 30 s / 1,155.1 ms ≈ **25** frames/day at SF12.

## ⚠️ Traps
- The 1 % is not a LoRaWAN protocol rule but a **regional regulation** (LoRaWAN stacks enforce it because the region requires it).
- The duty cycle applies **per sub-band**, so channel hopping across sub-bands increases the allowed traffic.
- TTN's limit is **airtime per day**, not a number of messages: SF matters enormously.

## 🚀 Beyond the book
- ETSI rules are evaluated over a **one-hour** observation window: 1 % = **36 s per hour** per sub-band.
- The **869.4–869.65 MHz** sub-band allows **10 %** and **500 mW ERP**: LoRaWAN puts the **RX2/downlink** channel (869.525 MHz) there so gateways can answer more often.
- The network can lower a device's aggregated duty cycle further with the **DutyCycleReq** MAC command ([MAC commands](../LoRaWAN_MAC/MAC_Commands.md)).
- **US915** has **no duty cycle** but a **400 ms dwell time** per transmission (FCC) — which forbids SF11/SF12 at 125 kHz.

## 🔗 Links
- ← [Throughput chain](./Throughput_Chain.md) · → [Modulation & demodulation](./Modulation_Demodulation.md) · related: [Channels & frequency plans](../LoRaWAN_MAC/Channels_Frequency_Plans.md)

<!-- refs:start -->

[b30]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"
[b31]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=31 "Book, PDF p.31"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Rules of the air · sheet 9/12  
⬅️ [The throughput chain: 6,836 bps → 1.73 bps](Throughput_Chain.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [Modulation & demodulation](Modulation_Demodulation.md)
<!-- nav:end -->
