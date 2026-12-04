# Subject 1 — IoT & LPWAN (Overview & Study Guide)

*Source: Book Ch. 1 "Embedded systems and the IoT" (§1.1–1.3, [p.10–15][b10]) · p. = PDF page (= printed page + 1)*

> **One sentence:** An **IoT end-device** is a **low-power, low-compute, small, cheap** embedded system that **talks over a wireless link**. Among the many wireless protocols, **LPWANs** (NB-IoT, LTE-M, Sigfox, **LoRaWAN**) trade **bandwidth** for **range** and **very low power**. LoRaWAN uses **free (ISM) bands** (868 MHz in Europe) and shares the air with **FDM** (channels), **TDM** (short, intermittent bursts) and **spread spectrum** (simultaneous transmissions on one channel, made possible by **Spreading Factors**, LoRa's equivalent of CDMA codes).

## The storyline

```
 M2M (machines talk without humans) ──► IoT = M2M widened to consumer uses
 IoT DEVICE = embedded system: low power · low compute · small · low price  + a WIRELESS LINK
   └► which wireless protocol? classify by RANGE × BANDWIDTH … and POWER (the hidden axis)
        NFC (no battery) · Zigbee · Bluetooth · Wi-Fi · 2G…5G · ► LPWAN: NB-IoT, LTE-M, Sigfox, LoRaWAN
 FREE ISM BANDS (no authorization, no fee): 13.56 MHz · 433 · 868 · 2.4 GHz · 5 GHz
   └► LoRa can use 433 / 868 / 2.4 GHz in Europe, but LoRaWAN uses ONLY 868 MHz
 SHARING THE AIR inside a band
   ├► FDM: split the band into channels (867.1, 867.3 … MHz)           ← LoRa uses it
   ├► TDM: transmit intermittently, leave the channel free              ← LoRa uses it (unsynchronized → collisions)
   └► SPREAD SPECTRUM: same time, same channel, signal structure        ← LoRa uses it (Chirp Spread Spectrum)
        proof with CODES: Hadamard matrix, 3 users decoded from one summed signal
        LoRa replaces codes by SPREADING FACTORS: SX1261 has 8 (SF5–SF12), LoRaWAN uses 6 (SF7–SF12)
```

## Table of contents

| Section | Sheets |
|---|---|
| **The IoT device** | [IoT, M2M & the IoT end-device](./IoT_and_M2M.md) |
| **Choosing a wireless technology** | [Range × bandwidth × power: LPWAN](./Wireless_Protocols_LPWAN.md) · [Free (ISM) frequency bands](./ISM_Frequency_Bands.md) |
| **Sharing the medium** | [FDM · TDM · Spread spectrum](./Medium_Sharing.md) · [Spreading codes (CDMA) worked example](./Spreading_Codes_CDMA.md) |
| **Practice** | [IOT exercises](./Self_Test/IOT_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/IOT-SelfTest-Questions.md) |

## Take-home messages
1. **IoT ≈ M2M widened**: automatic data exchange between systems **without human intervention**, now also in consumer uses ([p.10][b10]).
2. IoT devices are judged on **power, computing power, size, price**: an IoT device is **low** on all four, plus it **communicates wirelessly** ([p.10–11][b10]).
3. A range-vs-bandwidth chart **hides power consumption**: NFC looks "worst" yet runs **without any energy storage** ([p.11][b11]).
4. **LPWAN** = low bandwidth, long range, very low power: NB-IoT, LTE-M, and the **extremely** long-range, low-power **Sigfox** and **LoRaWAN** ([p.11][b11]).
5. **ISM bands** need **no authorization** and are **free of charge**; in Europe LoRaWAN uses **868 MHz only** ([p.11–12][b11]).
6. LoRa shares the medium with **FDM + TDM + spread spectrum**; because devices are **not synchronized**, **collisions** can occur ([p.12][b12]).
7. **Orthogonal codes** let several users transmit **at the same time on the same channel**; LoRa gets the same effect with **chirps** and **Spreading Factors** ([p.13–15][b13]).

## ⚠️ Traps
- **LoRa ≠ LoRaWAN**: LoRa (the modulation) can use 433 MHz, 868 MHz or 2.4 GHz; **LoRaWAN** in Europe uses **868 MHz only**.
- "Free band" means **licence-free and fee-free**, **not rule-free**: power limits and the **1 % duty cycle** still apply ([LoRa: duty cycle](../LoRa_PHY/Duty_Cycle_Fair_Use.md)).
- **TDM in LoRa is not scheduled**: devices just transmit rarely; there is **no synchronization**, so collisions remain possible.
- The CDMA example uses **orthogonal codes**; it **only works if orthogonality holds** and each user has a **different** code.
- **SF count:** the SX1261 offers **8** SF (SF5–SF12); **LoRaWAN uses 6** (SF7–SF12).

## 🚀 For advanced users
- Collision behaviour of unsynchronized LPWAN uplinks is that of **pure ALOHA**: throughput collapses as load grows, which is why **airtime** is the scarce resource of a LoRaWAN network (see [Time on Air](../LoRa_PHY/Time_on_Air.md) and [ADR](../LoRaWAN_MAC/Data_Rates_ADR.md)).
- Different SFs are only **quasi-orthogonal**: a strong signal at another SF can still disturb a weak one (inter-SF interference). The "8 simultaneous transmissions" of §1.3.3 is an idealization.
- Other regions use other ISM bands: US902–928, AS923, AU915, IN865, KR920… See [Regional Parameters](../LoRaWAN_MAC/Regional_Parameters.md).

## 🔗 Neighbours
→ next subject: [RADIO Overview](../Radio/RADIO_Overview.md) · map: [LoRaWAN mind map](../LoRaWAN_MarkMap.md) · [Formula sheet](../Formula_Sheet.md)

<!-- refs:start -->

[b10]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=10 "Book, PDF p.10"
[b11]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=11 "Book, PDF p.11"
[b12]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=12 "Book, PDF p.12"
[b13]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=13 "Book, PDF p.13"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › 📖 Study guide · sheet 1/8  
⬅️ [What changed since 2022](../Updates_Since_2022.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [IOT Glossary](IOT_Glossary.md)
<!-- nav:end -->
