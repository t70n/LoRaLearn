# RADIO Glossary — radio transmission & propagation

*Every term of Book Ch. 2 (plus Table 21 of §4.8.4), compact.*

## 1 · Units — [§2.1.1–2.1.2 p.16–17][b16]
- **PT / PR** — power transmitted / power received.
- **dB (decibel)** — ratio of two powers: $10\log_{10}(P_R/P_T)$; **negative = attenuation**, **positive = gain**.
- **+3 dB ≈ ×2 · +10 dB = ×10 · 0 dB = equality · −3 dB ≈ ÷2 · −10 dB = ÷10** (Table 8).
- **dBm** — power relative to **1 mW**: 0 dBm = 1 mW · 10 dBm = 10 mW · 3 dBm ≈ 2 mW · −3 dBm ≈ 0.5 mW · −10 dBm = 0.1 mW (Table 9).
- **Gain chain** — in dB the overall gain is a **sum** of block gains (+) and losses (−).

## 2 · Reception — [§2.1.3 p.17–19][b17]
- **Noise power PN** — unwanted power collected along with the signal.
- **RSSI (Received Signal Strength Indication)** — the **received power PR** (dBm).
- **Sensitivity** — the **minimum PR** (minimum RSSI) the receiver needs to retrieve the signal; below it the signal is **undetectable**.
- **SNR (Signal-to-Noise Ratio)** — PR / PN, in dB; can be **negative** in LoRa.
- **Reception conditions** — RSSI > sensitivity **and** SNR > minimum SNR.
- **Air loss / path loss** — attenuation along the propagation path (e.g. −60 dB in the exercise).
- **Antenna gain** — dB added at transmitter and receiver (e.g. +2 dB each).
- **Link budget** — **PT − sensitivity**: the total loss the link can absorb; **LoRa ≈ 157 dB**, **LTE ≈ 130 dB**.
- **Maximum PT (EU868)** — **14 dBm = 25 mW**.

## 3 · Distance — [§2.2 p.19][b19]
- **Loss formula** — $L = 10\log_{10}(D^2F^2\cdot1755)$, D in km, F in MHz (free-space loss).
- **Theoretical range** — distance at which the **whole link budget** is spent in the air: SX1272 (157 dB) → **1,946 km**; SX1262 (170 dB) → **8,696 km**.
- **World record (April 2020)** — **832 km** in EU868 with **25 mW / 14 dBm** (Thomas Telkamp and team).

## 4 · Datasheet — [§2.3 p.19–20][b19] · [§4.8.4 p.71][b71]
- **SX1262** — Semtech LoRa/FSK transceiver: 170 dB max link budget, +22 dBm or +15 dBm high-efficiency PA, 4.6 mA RX, DC-DC + LDO, up to 62.5 kbps LoRa / 300 kbps FSK, sensitivity down to −148 dBm.
- **Chips per symbol** — $2^{SF}$: 64 (SF6) … 4,096 (SF12).
- **LoRa demodulator SNR** — minimum SNR per SF: −5 dB (SF6), −7.5 dB (SF7) … −20 dB (SF12) (Table 10).
- **Sensitivity per SF (BW125)** — SF7 −123 dBm · SF8 −126 · SF9 −129 · SF10 −132 · SF11 −134.5 · SF12 −137 dBm (Table 21).

<!-- refs:start -->

[b16]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=16 "Book, PDF p.16"
[b17]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=17 "Book, PDF p.17"
[b19]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=19 "Book, PDF p.19"
[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › 📖 Study guide · sheet 2/8  
⬅️ [RADIO Overview](RADIO_Overview.md) · ➡️ [Decibels: dB & dBm](Decibels_dB_dBm.md)
<!-- nav:end -->
