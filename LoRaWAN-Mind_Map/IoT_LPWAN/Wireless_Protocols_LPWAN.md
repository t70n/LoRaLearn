# Range × Bandwidth × Power: Where LPWAN Sits

*IOT · Book §1.1.2 · [p.11][b11] · 🎯 Core*

> **In one sentence:** IoT protocols are usually placed on a **range × bandwidth** chart, but the chart **hides power consumption**; **LPWANs** sit at **long range, low bandwidth and very low power**, with **Sigfox and LoRaWAN** at the extreme.

## The chart (Figure 2 · [p.11][b11])
```
 Bandwidth ▲
           │                         5G
           │              Wi-Fi      4G
           │                         3G
           │     Bluetooth           2G
           │              Zigbee
           │                              LoRa / Sigfox
           │  NFC                         NB-IoT / LTE-M
           └──────────────────────────────────────────► Range
```
- At first glance the **top-right** (more range **and** more bandwidth) looks best and the **bottom-left** worst.
- **What is missing: power consumption.** NFC (bottom-left) is a **very low-power** protocol: it even runs **without any energy storage**.

## LPWAN — Low Power Wide Area Network

| Family | Members | Position |
|---|---|---|
| **Cellular LPWAN** | **NB-IoT**, **LTE-M** (LTE Cat M1) | low bandwidth, long range, very low power |
| **Non-cellular LPWAN** | **Sigfox**, **LoRaWAN** | **extremely** long range, **extremely** low power |

- **LoRaWAN = Long Range Wide Area Network**: a long-range standard with a **low data rate** and **low power** needs.
- Typical consequence: payloads of a **few bytes**, **a few messages per hour**, **years** on a battery (see [Throughput chain](../LoRa_PHY/Throughput_Chain.md)).

## ⚠️ Traps
- **Bandwidth and range are not the whole story** — always add the **power** axis.
- NB-IoT and LTE-M are LPWANs **too** (cellular, licensed spectrum); LoRaWAN and Sigfox use **licence-free** bands.

## 🚀 Beyond the book
- **Licensed vs unlicensed**: NB-IoT/LTE-M run in operators' licensed spectrum (no duty cycle, but a subscription and a SIM); LoRaWAN runs in ISM bands — anyone can deploy a gateway (see [Network types](../Networks_Servers/Network_Types.md)).
- LoRaWAN's typical data rates: **≈ 0.3 – 11 kbps** in EU868 ([Data rates](../LoRaWAN_MAC/Data_Rates_ADR.md)).

## 🔗 Links
- ← [IoT, M2M & the IoT end-device](./IoT_and_M2M.md) · → [Free (ISM) frequency bands](./ISM_Frequency_Bands.md)

<!-- refs:start -->

[b11]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=11 "Book, PDF p.11"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › Choosing a wireless technology · sheet 4/8  
⬅️ [IoT, M2M & the IoT end-device](IoT_and_M2M.md) · 🗺️ [IOT Overview](IOT_Overview.md) · ➡️ [Free (ISM) frequency bands](ISM_Frequency_Bands.md)
<!-- nav:end -->
