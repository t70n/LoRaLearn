# Coding Rate (Error Correction)

*LORA · Book §3.2.2–3.2.3 · [p.25–27][b25] · 🎯 Core · 🧮 verified*

> **In one sentence:** The **coding rate** adds redundant bits for **error detection and correction**: with CR = 4/(4+n) you send 4+n bits for every 4 useful bits, so the useful bit rate is divided by the **overhead ratio** (1.25 for the usual 4/5).

## The four coding rates (Table 12 · [p.26][b26])

| CodingRate parameter (RegModemConfig1) | Cyclic coding rate | Overhead ratio |
|---|---|---|
| 1 | 4/5 | 1.25 |
| 2 | 4/6 | 1.5 |
| 3 | 4/7 | 1.75 |
| 4 | 4/8 | 2 |

Example: CR = 4/8 → 8 bits transmitted for 4 useful bits → **twice** as many bits ([p.25][b25]).

## Bit rate with coding

$$R_b = SF\cdot\frac{BW}{2^{SF}}\cdot\frac{4}{4+CR}$$

🧮 **Exercise ([p.26][b26]):** CR 4/5 → SF7: 6,836 / 1.25 = **5,469 bps** · SF12: 366 / 1.25 = **293 bps**.
✅ The transceiver documentation agrees (Table 13): BW 125 kHz, SF12, CR 4/5 → **293 bps**, sensitivity **−136 dBm**.
🧮 **LoRa modem calculator ([p.27][b27]):** "equivalent bitrate" **5,468.75 bps** (SF7) and **292.97 bps** (SF12).

## The LoRa modem calculator ([p.26–27][b26])
A small **Semtech** program that simulates a LoRa transmission from its parameters (channel, SF, BW, CR, preamble, payload length, header, CRC, low-data-rate optimization) and outputs **Time on Air**, **symbol time**, **equivalent bit rate**, **link budget** and **receiver sensitivity**. Versions exist for the **SX1272** and the **SX1261/SX1262**, plus online simulators.

## ⚠️ Traps
- In the **ToA formula** the CR parameter is the **integer 1–4**, not the fraction.
- The **PHY header** is always sent at **CR 4/8**, whatever the payload's CR ([PHY layer](../Frame/PHY_Layer.md)).

## 🚀 Beyond the book
- LoRaWAN uses **CR 4/5** for all regular uplinks and downlinks.
- A higher CR helps against **short interference bursts** (the code words are interleaved over several symbols), but costs airtime: it does not lower the SNR threshold the way a higher SF does.

## 🔗 Links
- ← [Symbol time & bit rate](./Symbol_Time_Bit_Rate.md) · → [Time on Air](./Time_on_Air.md)

<!-- refs:start -->

[b25]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"
[b26]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=26 "Book, PDF p.26"
[b27]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=27 "Book, PDF p.27"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Speed · sheet 6/12  
⬅️ [Symbol time & bit rate](Symbol_Time_Bit_Rate.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [Time on Air](Time_on_Air.md)
<!-- nav:end -->
