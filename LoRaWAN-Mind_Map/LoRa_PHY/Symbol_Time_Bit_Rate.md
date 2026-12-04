# Symbol Time & Bit Rate

*LORA · Book §3.1.2, §3.2.1 · [p.24–25][b24] · 🎯 Core · 🧮 verified*

> **In one sentence:** A symbol lasts $2^{SF}/BW$ — **doubling with each SF step** and **halving when BW doubles** — and since it carries SF bits, the bit rate is $SF\cdot BW/2^{SF}$: **6,836 bps at SF7** but only **366 bps at SF12** (125 kHz).

## Symbol time (Figure 14 · [p.24][b24])

$$T_{symbol}=\frac{2^{SF}}{\text{Bandwidth}}\qquad F_{symbol}=\frac{1}{T_{symbol}}=\frac{\text{Bandwidth}}{2^{SF}}$$

- The higher the SF, the longer the symbol: SF8 lasts **twice** SF7, and so on up to SF12.
- $T_{symbol}$ is **inversely proportional to the bandwidth**.

| SF (BW 125 kHz) | $T_{symbol}$ (Table 11) |
|---|---|
| SF7 | 1.024 ms |
| SF8 | 2.048 ms |
| SF9 | 4.096 ms |
| SF10 | 8.192 ms |
| SF11 | 16.384 ms |
| SF12 | 32.768 ms |

## Bit rate ([p.25][b25])

$$R_b = SF\cdot\frac{\text{Bandwidth}}{2^{SF}}$$

- **The higher the SF, the lower the bit rate. The higher the bandwidth, the higher the bit rate.**

🧮 **Exercise ([p.25][b25]):** SF7, 125 kHz → **6,836 bps** · SF12, 125 kHz → **366 bps**.

| DR (EU868) | SF / BW | Raw $R_b$ | With CR 4/5 |
|---|---|---|---|
| DR0 | SF12 / 125 | 366 | 293 |
| DR1 | SF11 / 125 | 671 | 537 |
| DR2 | SF10 / 125 | 1,221 | 977 |
| DR3 | SF9 / 125 | 2,197 | 1,758 |
| DR4 | SF8 / 125 | 3,906 | 3,125 |
| DR5 | SF7 / 125 | 6,836 | 5,469 |
| DR6 | SF7 / 250 | 13,672 | 10,938 |

The coding-rate column is explained in [Coding Rate](./Coding_Rate.md).

## ⚠️ Traps
- SF12 is **32 ×** slower per symbol than SF7 ($2^5$), and **≈ 19 ×** slower in bit rate (because each SF12 symbol carries 12 bits vs 7).
- These are **instantaneous** rates during the payload; preamble, header, LoRaWAN fields and the duty cycle reduce the real throughput a lot ([Throughput chain](./Throughput_Chain.md)).

## 🚀 Beyond the book
- The Regional Parameters quote **250 bps (DR0)** and **440 bps (DR1)**, not 293/537: at SF11–SF12 / 125 kHz the **low-data-rate optimization** carries **SF − 2 bits per symbol** ($10\cdot125000/4096\cdot0.8\approx244$ bps).
- 500 kHz channels (e.g. US915 DR4 = SF8/500 kHz, 12.5 kbps) exist in other regions.

## 🔗 Links
- ← [Symbols & SF](./Symbols_Spreading_Factor.md) · → [Coding Rate](./Coding_Rate.md) · related: [Data rates (DR) & ADR](../LoRaWAN_MAC/Data_Rates_ADR.md)

<!-- refs:start -->

[b24]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=24 "Book, PDF p.24"
[b25]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Speed · sheet 5/12  
⬅️ [Symbols & Spreading Factor](Symbols_Spreading_Factor.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [Coding Rate (error correction)](Coding_Rate.md)
<!-- nav:end -->
