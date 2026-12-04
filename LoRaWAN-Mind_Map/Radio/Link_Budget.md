# Link Budget

*RADIO · Book §2.1.3 · [p.18–19][b18] · 🎯 Core · 🧮 verified*

> **In one sentence:** The **link budget** is the difference between the **transmitted power** and the receiver's **sensitivity** — the total loss a link can absorb before the signal is lost; LoRa's is ≈ **157 dB**, far above LTE's ≈ **130 dB**.

## Definition ([p.18–19][b18])

$$\text{Link budget (dB)} = P_T\,(\text{dBm}) - \text{Sensitivity}\,(\text{dBm})$$

"Once you have **spent** the link budget along the transmission path, the signal is **lost**."

## Worked exercise ([p.18][b18])
Transmitter **13 dBm**, TX antenna **+2 dB**, air loss **−60 dB**, RX antenna **+2 dB**, receiver sensitivity **−80 dBm**:

| Step | Value |
|---|---|
| Received power | 13 + 2 − 60 + 2 = **−43 dBm** |
| Compare | −43 dBm > −80 dBm → **received** ✅ |
| Link budget | 13 − (−80) = **93 dB** |

## Orders of magnitude ([p.19][b19])

| Technology | Link budget |
|---|---|
| **LoRa** (SX1272) | ≈ **157 dB** |
| LTE (4G) | ≈ 130 dB |
| SX1262 datasheet | **170 dB** = 22 dBm + 148 dB |
| SX1262 in Europe (14 dBm) | **162 dB** |

27 dB more than LTE = a factor **≈ 500** in power.

## ⚠️ Traps
- Link budget uses **sensitivity**, not the RSSI.
- Antenna gains **add** to the budget in practice (the book's exercise includes them; the 157/170 dB figures do not).
- Raising PT is **capped** (14 dBm in EU868) → a better budget comes from **sensitivity** (i.e. a higher SF or narrower bandwidth).

## 🚀 Beyond the book
- A link **margin** (e.g. 10 dB) is kept for fading and weather; ADR algorithms use such an **installation margin** before lowering SF ([ADR](../LoRaWAN_MAC/Data_Rates_ADR.md)).
- The LinkCheckAns MAC command returns the **margin** (dB above the demodulation floor) of the last uplink ([MAC commands](../LoRaWAN_MAC/MAC_Commands.md)).

## 🔗 Links
- ← [RSSI, sensitivity & SNR](./RSSI_SNR_Sensitivity.md) · → [Path loss & range](./Path_Loss_Range.md)

<!-- refs:start -->

[b18]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"
[b19]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=19 "Book, PDF p.19"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › Receiving a signal · sheet 5/8  
⬅️ [RSSI, sensitivity & SNR](RSSI_SNR_Sensitivity.md) · 🗺️ [RADIO Overview](RADIO_Overview.md) · ➡️ [Path loss & theoretical range](Path_Loss_Range.md)
<!-- nav:end -->
