# RSSI, Sensitivity & SNR

*RADIO · Book §2.1.3 · [p.17–18][b17] · 🎯 Core*

> **In one sentence:** The receiver gets a fraction of the transmitted power (**RSSI**) plus **noise**; it can decode only if the RSSI is **above its sensitivity** and the **SNR** is **above a minimum** — two separate conditions.

## Definitions (Figure 6 · [p.18][b18])

| Quantity | Definition | Unit |
|---|---|---|
| **RSSI** — Received Signal Strength Indication | the **power received**, PR | dBm |
| **Sensitivity** | the **minimum PR** (minimum RSSI) needed to retrieve the signal; below it the signal is **undetectable** | dBm |
| **SNR** — Signal-to-Noise Ratio | **PR / PN** (received power over noise power) | dB |

All are expressed in decibels (dB or dBm).

## The two reception conditions ([p.18][b18])
1. **RSSI > sensitivity** of the receiver.
2. **SNR ≥ minimum SNR** the demodulator can handle (for LoRa it depends on the SF: −7.5 dB at SF7 … −20 dB at SF12, see [datasheet](./Transceiver_Datasheet.md)).

## Reading real values ([p.18][b18])
Gateway log of an uplink: `"rssi": -13, "snr": 9.5` → **very strong** signal and **very good** SNR: the device was a few metres from the gateway. Far devices show RSSI near −120 dBm and **negative** SNR.

## If PR is too low ([p.18][b18])
- **Increase PT** — only up to the regulatory cap: **14 dBm (25 mW)** in the 868 MHz band.
- **Improve the receiver's sensitivity** — what LoRa chip designers work on.
- What matters in the end is the **difference PT − sensitivity** → the [link budget](./Link_Budget.md).

## ⚠️ Traps
- RSSI and SNR measure **different things**: a signal can be strong (RSSI high) and still unusable in heavy interference (SNR low), or weak but decodable (LoRa at negative SNR).
- **More negative sensitivity = better receiver.**
- The **ADR** algorithm uses **both** RSSI and SNR margins ([ADR](../LoRaWAN_MAC/Data_Rates_ADR.md)).

## 🚀 Beyond the book
- The noise floor of a 125 kHz channel is ≈ −174 + 51 = **−123 dBm** (+ receiver noise figure). A LoRa signal at −130 dBm is thus **below the noise** → negative SNR, still decodable at SF ≥ 9.
- In ChirpStack / TTS uplink metadata, look at `rssi`, `snr` (or `lsnr` in the Semtech UDP JSON) per gateway — the NS uses them for [downlink gateway selection](../LoRaWAN_MAC/Device_Classes.md) and ADR.

## 🔗 Links
- ← [Decibels](./Decibels_dB_dBm.md) · → [Link budget](./Link_Budget.md)

<!-- refs:start -->

[b17]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=17 "Book, PDF p.17"
[b18]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › Receiving a signal · sheet 4/8  
⬅️ [Decibels: dB & dBm](Decibels_dB_dBm.md) · 🗺️ [RADIO Overview](RADIO_Overview.md) · ➡️ [Link budget](Link_Budget.md)
<!-- nav:end -->
