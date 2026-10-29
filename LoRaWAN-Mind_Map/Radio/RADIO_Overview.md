# Subject 2 — Radio Fundamentals (Overview & Study Guide)

*Source: Book Ch. 2 "Radio transmission and propagation" (§2.1–2.3, [p.16–20][b16]) + Table 21 (§4.8.4, [p.71][b71]) · p. = PDF page*

> **One sentence:** Radio powers span huge ranges, so we count in **dB** (ratios) and **dBm** (power vs 1 mW), where gains and losses just **add**; a signal is received only if its **RSSI exceeds the receiver's sensitivity** and its **SNR stays above a threshold**; the **link budget** (transmit power − sensitivity) is the loss you can afford, and LoRa's ≈ **157 dB** — thanks to **Spreading Factors that decode 20 dB below the noise** — gives its long range.

## The storyline

```
 POWERS spread over many orders of magnitude → work in DECIBELS
   dB  = 10·log10(PR/PT)     (+ = gain, − = attenuation)   +3 dB ≈ ×2 · +10 dB = ×10
   dBm = 10·log10(P / 1 mW)  0 dBm = 1 mW · 14 dBm = 25 mW · 2 W = 33 dBm
 RECEPTION:  PR = RSSI   ·  noise PN  ·  SNR = PR/PN
   received ⇔ (1) RSSI > SENSITIVITY  and  (2) SNR > minimum SNR
 LINK BUDGET = PT − sensitivity  (13 dBm + 80 dB = 93 dB)  → LoRa ≈ 157 dB vs LTE ≈ 130 dB
   PT is capped (EU868: 14 dBm) → designers improve SENSITIVITY
 PATH LOSS (free space): Loss = 10·log10(D²·F²·1755) → theoretical range 1,946 km (157 dB)
   real record: 832 km, 25 mW (April 2020)
 DATASHEET (SX1262): +22 dBm, −148 dBm → 170 dB (EU: 14 dBm → 162 dB)
   SF ↑ ⇒ demodulates at lower SNR (SF7 −7.5 dB … SF12 −20 dB) but chips ×2 per SF ⇒ slower
```

## Table of contents
| Section | Sheets |
|---|---|
| **Units** | [Decibels: dB & dBm](./Decibels_dB_dBm.md) |
| **Receiving a signal** | [RSSI, sensitivity & SNR](./RSSI_SNR_Sensitivity.md) · [Link budget](./Link_Budget.md) · [Path loss & range](./Path_Loss_Range.md) |
| **Reading a datasheet** | [SX1262 features & SF–SNR table](./Transceiver_Datasheet.md) |
| **Practice** | [RADIO exercises](./Self_Test/RADIO_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/RADIO-SelfTest-Questions.md) |

## Formula sheet
| Formula | Meaning |
|---|---|
| $G_{dB}=10\log_{10}(P_R/P_T)$ · $P_R/P_T=10^{G_{dB}/10}$ | power ratio in dB and back |
| $P_{dBm}=10\log_{10}\!\left(\frac{P_W}{0.001}\right)$ · $P_W=0.001\cdot10^{P_{dBm}/10}$ | dBm ↔ watt |
| $P_R = P_T + G_{ant,T} - L_{path} + G_{ant,R}$ (all in dB/dBm) | received power (RSSI) |
| received ⇔ $P_R >$ sensitivity **and** SNR > SNR$_{min}$ | reception conditions |
| link budget $= P_T - $ sensitivity | maximum loss the link can absorb |
| $L = 10\log_{10}(D^2F^2\cdot1755)$, D in km, F in MHz | free-space loss (book) $= 20\log D + 20\log F + 32.44$ |
| $D = \sqrt{10^{L/10}/(1755\,F^2)}$ | theoretical range if the whole budget is spent in the air |

## Numbers to remember
+3 dB ≈ ×2 · +10 dB = ×10 · −6 dB = ×0.25 · 0 dBm = 1 mW · **14 dBm = 25 mW** (EU868 max) · 2 W = 33 dBm · link budget **LoRa ≈ 157 dB**, **LTE ≈ 130 dB** · SX1262 **170 dB** (22 + 148) / **162 dB** in Europe · range on paper **1,946 km** (157 dB) / **8,696 km** (170 dB) · record **832 km** · min SNR **SF7 −7.5 dB … SF12 −20 dB** (2.5 dB per SF) · sensitivity BW125 **SF7 −123 dBm … SF12 −137 dBm**.

## Take-home messages
1. dB turns products into **sums**: chain gains and losses with **+ and −** only ([p.16][b16]).
2. **RSSI** is the received power; **sensitivity** is the weakest receivable RSSI; **SNR** compares signal to noise ([p.18][b18]).
3. Both conditions are needed: **RSSI > sensitivity and SNR > threshold** ([p.18][b18]).
4. **Link budget = PT − sensitivity**; once spent along the path, the signal is lost ([p.18–19][b18]).
5. Transmit power is **capped by regulation** (14 dBm in EU868) → progress comes from **better sensitivity** ([p.18][b18]).
6. Higher **SF** = decoding at **lower SNR** (down to −20 dB, i.e. noise **100×** stronger than the signal) but **more chips → slower** ([p.20][b20]).

## ⚠️ Traps
- **dB is a ratio, dBm an absolute power.** Add dB to dBm (13 dBm + 2 dB = 15 dBm); never add two dBm values.
- A **more negative** sensitivity is **better** (−137 dBm beats −123 dBm).
- A **negative SNR** can still be decodable in LoRa — that is the point of spread spectrum.
- The **theoretical range** (thousands of km) assumes free space and the full budget spent in the air: **not** a real range.
- The 170 dB of the SX1262 uses **22 dBm**, illegal in EU868 → **162 dB** with 14 dBm.

## 🚀 For advanced users
- **Sensitivity from first principles:** $S = -174 + 10\log_{10}(BW) + NF + SNR_{min}$ (dBm). With BW = 125 kHz and NF ≈ 6 dB: SF7 → −124.5 dBm … SF12 → −137 dBm (Table 21 within ~1.5 dB). The SX1262's **−148 dBm** is reached with the **narrowest bandwidth** (7.8 kHz) at SF12.
- **EU868 limit** is expressed as **14 dBm ERP ≈ 16 dBm EIRP** (EIRP = ERP + 2.15 dB); the LoRaWAN Regional Parameters use **MaxEIRP = 16 dBm** for EU868.
- Real links lose far more than free space: **obstacles, Fresnel-zone clearance, indoor penetration** → typically **a few km in cities**, **10–15 km in open country**; extreme records need clear line of sight from high altitude.

## 🔗 Neighbours
← [IOT Overview](../IoT_LPWAN/IOT_Overview.md) · → [LORA Overview](../LoRa_PHY/LORA_Overview.md) · [Formula sheet](../Formula_Sheet.md)

<!-- refs:start -->

[b16]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=16 "Book, PDF p.16"
[b18]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"
[b20]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=20 "Book, PDF p.20"
[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › 📖 Study guide · sheet 1/8  
⬅️ [IOT exercises (book + extra, answers hidden)](../IoT_LPWAN/Self_Test/IOT_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [RADIO Glossary](RADIO_Glossary.md)
<!-- nav:end -->
