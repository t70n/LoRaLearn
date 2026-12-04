# Reading a Transceiver Datasheet: SX1262 & the SF–SNR Table

*RADIO · Book §2.3 · [p.19–20][b19] · Table 21 [§4.8.4 p.71][b71] · Table 13 [p.26][b26] · 🎯 Core*

> **In one sentence:** The SX1262's **170 dB** link budget is simply **22 dBm + 148 dB**, reduced to **162 dB** by the 14 dBm European cap; its secret is the **Spreading Factor**: each SF step lets the demodulator work **2.5 dB deeper below the noise** at the price of **twice as many chips**.

## SX1262 main features (Figure 7 · [p.20][b20])
- LoRa **and FSK** modem
- **170 dB** maximum link budget (SX1262 / 68)
- **+22 dBm** or **+15 dBm** high-efficiency power amplifier
- Low RX current **4.6 mA**
- Integrated **DC-DC converter and LDO**
- Programmable bit rate up to **62.5 kbps LoRa** and **300 kbps FSK**
- High sensitivity down to **−148 dBm**

**Check:** 22 dBm − (−148 dBm) = **170 dB** · with the EU868 cap: 14 + 148 = **162 dB** ([p.20][b20]).

## The SF–SNR table (Table 10 · [p.20][b20])

| SF | Chips / symbol | LoRa demodulator SNR |
|---|---|---|
| 6 | 64 | −5 dB |
| 7 | 128 | −7.5 dB |
| 8 | 256 | −10 dB |
| 9 | 512 | −12.5 dB |
| 10 | 1,024 | −15 dB |
| 11 | 2,048 | −17.5 dB |
| 12 | 4,096 | −20 dB |

- SF8 decodes at **−10 dB**: noise **10 ×** stronger than the signal. SF12 at **−20 dB**: noise **100 ×** stronger.
- But chips **double** with each SF → longer transmission → lower bit rate ([Symbol time & bit rate](../LoRa_PHY/Symbol_Time_Bit_Rate.md)).

## Sensitivity per SF at 125 kHz (Table 21 · [p.71][b71])

| SF | Sensitivity | Minimum SNR |
|---|---|---|
| 7 | −123 dBm | −7.5 dB |
| 8 | −126 dBm | −10 dB |
| 9 | −129 dBm | −12.5 dB |
| 10 | −132 dBm | −15 dB |
| 11 | −134.5 dBm | −17.5 dB |
| 12 | −137 dBm | −20 dB |

Table 13 ([p.26][b26]) gives **−136 dBm** for SF12 / 125 kHz / CR 4/5 (293 bps) — same order.

## ⚠️ Traps
- **−148 dBm is not the BW125 sensitivity**; it needs the narrowest bandwidth (see below).
- SF6 (and SF5) exist on the chip but are **not used by LoRaWAN** (SF7–SF12).

## 🚀 Beyond the book
- $S = -174 + 10\log_{10}(BW) + NF + SNR_{min}$ dBm. BW 125 kHz, NF 6 dB: SF12 → −137 dBm ✓. BW **7.8 kHz** → about **−149 dBm** ≈ the datasheet's −148 dBm.
- Newer chips (LR1110/LR1120, SX1261/2 successors) add **LR-FHSS** modulation and GNSS/Wi-Fi scanning for geolocation.

## 🔗 Links
- ← [Path loss & range](./Path_Loss_Range.md) · → next subject: [LORA Overview](../LoRa_PHY/LORA_Overview.md) · related: [Power, SF & range trade-off](../LoRaWAN_MAC/Power_Range_Tradeoff.md)

<!-- refs:start -->

[b19]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=19 "Book, PDF p.19"
[b20]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=20 "Book, PDF p.20"
[b26]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=26 "Book, PDF p.26"
[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › Reading a datasheet · sheet 7/8  
⬅️ [Path loss & theoretical range](Path_Loss_Range.md) · 🗺️ [RADIO Overview](RADIO_Overview.md) · ➡️ [RADIO exercises](Self_Test/RADIO_Exercises.md)
<!-- nav:end -->
