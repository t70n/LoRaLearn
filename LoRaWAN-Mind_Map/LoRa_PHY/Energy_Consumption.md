# Energy Consumption

*LORA · Book §3.5 · [p.36][b36] · §4.8.4 [p.71][b71] · 🎯 Core*

> **In one sentence:** LoRaWAN targets **years on a battery**; the energy a device spends depends mostly on **how long its radio is on (Time on Air)** and **how much power it transmits**, plus retransmissions, acknowledgements and standby current.

## The seven factors ([p.36][b36])
1. The **amount of data** to transmit (payload)
2. The **Spreading Factor**
3. **Collisions** at emission (→ retransmissions)
4. Requests for **acknowledgement** of transmitted frames
5. The **duty cycle**
6. The **transmission power** of the transceiver
7. The **power consumed in standby** between two transmissions

An online simulator gives a first approximation of consumption and battery life ([p.36][b36]).

## The two dominant levers ([§4.8.4 p.71][b71])

| Lever | Effect | Limit |
|---|---|---|
| **Reduce TX power** (PT) | less current while transmitting | possible only if the **margin** between received power and gateway sensitivity is large enough |
| **Reduce Time on Air** (lower SF) | SF − 1 ⇒ ToA ÷ 2 | lower SF ⇒ **worse sensitivity** (−137 → −123 dBm from SF12 to SF7) |

Both reduce range → adjust them **together**, empirically from RSSI/SNR, or let the network do it with **ADR** ([Power, SF & range](../LoRaWAN_MAC/Power_Range_Tradeoff.md)).

## ⚠️ Traps
- Confirmed messages cost **twice**: the device must also open receive windows and possibly retransmit.
- A device that **listens** a lot (class C) consumes far more than a class A device ([Device classes](../LoRaWAN_MAC/Device_Classes.md)).

## 🚀 Beyond the book
- Typical budget of a class A sensor: **sleep current (µA)** dominates over a day, **TX bursts (tens of mA)** dominate per message; a 14-byte SF12 uplink costs ≈ 25 × the energy of the same uplink at SF7.
- Energy also goes to **RX windows** (≈ 5 mA during RX1/RX2) and to the **MCU** — stacks and architectures matter ([End-device design](../End_Device/DEV_Overview.md)).

## 🔗 Links
- ← [Modulation & demodulation](./Modulation_Demodulation.md) · → next subject: [WAN Overview](../LoRaWAN_MAC/WAN_Overview.md)

<!-- refs:start -->

[b36]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=36 "Book, PDF p.36"
[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Inside the modem · sheet 11/12  
⬅️ [Modulation & demodulation](Modulation_Demodulation.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [LORA exercises](Self_Test/LORA_Exercises.md)
<!-- nav:end -->
