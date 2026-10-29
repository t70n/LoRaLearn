# LORA — Exercises (answers hidden: click ▸ to reveal)

*Part A = the book's exercises (Ch. 3), worked · Part B = extra calculations · every number re-computed by a short script (BW 125 kHz, CR 4/5, preamble 8 unless stated)*

---

## Part A — The book's exercises

**A1 — Chirp limits ([p.22][b22]).** Channel 868.1 MHz, BW 125 kHz: start and end frequency of the chirp?
<details><summary>Answer</summary>

868,100,000 ∓ 62,500 → **868,037,500 Hz** to **868,162,500 Hz**. → [CSS](../Chirp_Spread_Spectrum.md)
</details>

**A2 — Bit rate ([p.25][b25]).** Bit rate for (SF7, 125 kHz) and (SF12, 125 kHz)?
<details><summary>Answer</summary>

$7\cdot125000/128$ = **6,836 bps** · $12\cdot125000/4096$ = **366 bps**. → [Bit rate](../Symbol_Time_Bit_Rate.md)
</details>

**A3 — With CR 4/5 ([p.26][b26]).** Same two cases with CR 4/5? Check with the modem calculator.
<details><summary>Answer</summary>

÷ 1.25 → **5,469 bps** and **293 bps** (calculator: 5,468.75 and 292.97 bps). → [Coding Rate](../Coding_Rate.md)
</details>

**A4 — PHY payload rate ([p.28][b28]).** ToA of a 1-byte PHY payload at SF7 and SF12, and the resulting payload bit rate?
<details><summary>Answer</summary>

**25.85 ms** and **827.39 ms** → 8 / 25.85 ms = **309.3 bps** · 8 / 827.39 ms ≈ **9.6 bps**. → [Time on Air](../Time_on_Air.md)
</details>

**A5 — LoRaWAN user rate ([p.30][b30]).** One temperature byte in LoRaWAN (14-byte PHY payload): ToA and user bit rate at SF7 and SF12?
<details><summary>Answer</summary>

ToA **46.3 ms** and **1,155.1 ms** → **172.7 bps** and **6.9 bps**. → [Throughput chain](../Throughput_Chain.md)
</details>

**A6 — Duty cycle ([p.30][b30]).** With the 1 % duty cycle, what are the average user bit rates? How long must the SF7 device stay silent?
<details><summary>Answer</summary>

**1.73 bps** and **0.07 bps** · silence 99 × 46.3 ms = **4.58 s**. → [Duty cycle](../Duty_Cycle_Fair_Use.md)
</details>

**A7 — ToA by the formula ([p.31–32][b31]).** Verify the 46.3 ms of Figure 20 with the $n_{symbol}$ formula.
<details><summary>Answer</summary>

$n_{symbol}=(8+4.25)+8+\lceil(112-28+28+16)/28\rceil\cdot5 = 12.25+8+25 = 45.25$ symbols × 1.024 ms = **46.3 ms**. → [Time on Air](../Time_on_Air.md)
</details>

---

## Part B — Extra calculations

**B1 — Symbol times.** $T_{symbol}$ for SF9 at 125 kHz, SF9 at 250 kHz, SF12 at 500 kHz?
<details><summary>Answer</summary>

512 / 125 kHz = **4.096 ms** · 512 / 250 kHz = **2.048 ms** · 4096 / 500 kHz = **8.192 ms**.
</details>

**B2 — SF12 with the formula.** Compute the ToA of a 14-byte PHY payload at SF12 (DE = 1).
<details><summary>Answer</summary>

$\lceil(112-48+28+16)/(4\cdot10)\rceil = \lceil2.7\rceil = 3$ → 3 × 5 = 15 → $n$ = 12.25 + 8 + 15 = **35.25** symbols × 32.768 ms = **1,155.1 ms** ✓ (Figure 21).
</details>

**B3 — Symbol frequency step.** In SF2 at 125 kHz, symbols start every 31.25 kHz. What is the step at SF7?
<details><summary>Answer</summary>

$BW/2^{SF}$ = 125,000 / 128 ≈ **977 Hz** between consecutive symbol values. → [Symbols & SF](../Symbols_Spreading_Factor.md)
</details>

**B4 — Fair use.** How many 14-byte uplinks per day does TTN's 30 s rule allow at SF7, SF9 and SF12?
<details><summary>Answer</summary>

30 / 0.0463 ≈ **647** · 30 / 0.1649 ≈ **181** · 30 / 1.1551 ≈ **25**. → [Fair use](../Duty_Cycle_Fair_Use.md)
</details>

**B5 — Duty cycle per hour.** Under 1 % (36 s per hour per sub-band), how many 14-byte frames per hour can a device send at SF7 and at SF12 on one sub-band?
<details><summary>Answer</summary>

36 / 0.0463 ≈ **776** at SF7 · 36 / 1.1551 ≈ **31** at SF12.
</details>

**B6 — Sub-bands.** A device has just sent on 868.3 MHz. Can it immediately send on 868.5 MHz? On 867.5 MHz?
<details><summary>Answer</summary>

868.5 MHz is in the **same** 868.0–868.6 MHz sub-band → **no** (wait 99 × ToA). 867.5 MHz is in the **863–868 MHz** sub-band → **yes**, its own 1 % budget is still free. → [Duty cycle](../Duty_Cycle_Fair_Use.md)
</details>

**B7 — ⭐ Why 250 bps for DR0?** The Regional Parameters list DR0 at 250 bps, the book's formula gives 293 bps. Explain.
<details><summary>Answer</summary>

At SF12/125 kHz **low-data-rate optimization** is on: the payload carries **SF − 2 = 10 bits per symbol** → $10\cdot125000/4096\cdot4/5 \approx 244$ bps ≈ **250 bps**. → [Bit rate](../Symbol_Time_Bit_Rate.md)
</details>

<!-- refs:start -->

[b22]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=22 "Book, PDF p.22"
[b25]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"
[b26]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=26 "Book, PDF p.26"
[b28]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=28 "Book, PDF p.28"
[b30]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"
[b31]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=31 "Book, PDF p.31"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Practice · sheet 12/12  
⬅️ [Energy consumption](../Energy_Consumption.md) · 🗺️ [LORA Overview](../LORA_Overview.md) · ➡️ [WAN Overview](../../LoRaWAN_MAC/WAN_Overview.md)
<!-- nav:end -->
