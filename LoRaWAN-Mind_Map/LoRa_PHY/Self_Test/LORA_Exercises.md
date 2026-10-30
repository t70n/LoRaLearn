# LORA — Exercises (answers hidden: click ▸ to reveal)

*Part A = core exercises · Part B = further calculations · every number re-computed by a short script (BW 125 kHz, CR 4/5, preamble 8 unless stated)*

---

## Part A — Core exercises

**A1 — Chirp limits.** Channel 868.1 MHz, BW 125 kHz: start and end frequency of the chirp?
<details><summary>Answer</summary>

868,100,000 ∓ 62,500 → **868,037,500 Hz** to **868,162,500 Hz**. → [CSS](../Chirp_Spread_Spectrum.md)
</details>

**A2 — Bit rate.** Bit rate for (SF7, 125 kHz) and (SF12, 125 kHz)?
<details><summary>Answer</summary>

$7\cdot125000/128$ = **6,836 bps** · $12\cdot125000/4096$ = **366 bps**. → [Bit rate](../Symbol_Time_Bit_Rate.md)
</details>

**A3 — With CR 4/5.** Same two cases with a coding rate of 4/5?
<details><summary>Answer</summary>

÷ 1.25 → **5,469 bps** and **293 bps**. → [Coding Rate](../Coding_Rate.md)
</details>

**A4 — PHY payload rate.** ToA of a 1-byte PHY payload at SF7 and SF12, and the resulting payload bit rate?
<details><summary>Answer</summary>

**25.85 ms** and **827.39 ms** → 8 / 25.85 ms = **309.3 bps** · 8 / 827.39 ms ≈ **9.6 bps**. → [Time on Air](../Time_on_Air.md)
</details>

**A5 — LoRaWAN user rate.** One temperature byte in LoRaWAN (14-byte PHY payload): ToA and user bit rate at SF7 and SF12?
<details><summary>Answer</summary>

ToA **46.3 ms** and **1,155.1 ms** → **172.7 bps** and **6.9 bps**. → [Throughput chain](../Throughput_Chain.md)
</details>

**A6 — Duty cycle.** Under a 1 % duty cycle, what do the user bit rates of A5 become on average? How long must the SF7 device stay silent after each frame?
<details><summary>Answer</summary>

**1.73 bps** and **0.07 bps** · silence 99 × 46.3 ms = **4.58 s**. → [Duty cycle](../Duty_Cycle_Fair_Use.md)
</details>

**A7 — ToA by the formula.** Using $n_{symbol}=12.25+8+\lceil(8P-4SF+44)/(4SF)\rceil\cdot5$, with $T_{symbol}=2^{SF}/BW$, compute the Time on Air of a 14-byte payload at SF7.
<details><summary>Answer</summary>

$n_{symbol}=(8+4.25)+8+\lceil(112-28+28+16)/28\rceil\cdot5 = 12.25+8+25 = 45.25$ symbols × 1.024 ms = **46.3 ms**. → [Time on Air](../Time_on_Air.md)
</details>

---

## Part B — Further calculations

**B1 — Symbol times.** $T_{symbol}$ for SF9 at 125 kHz, SF9 at 250 kHz, SF12 at 500 kHz?
<details><summary>Answer</summary>

512 / 125 kHz = **4.096 ms** · 512 / 250 kHz = **2.048 ms** · 4096 / 500 kHz = **8.192 ms**.
</details>

**B2 — SF12 with the formula.** Compute the ToA of a 14-byte PHY payload at SF12. Low-data-rate optimization is on, so the fraction of A7 is divided by $4(SF-2)$ instead of $4SF$.
<details><summary>Answer</summary>

$\lceil(112-48+28+16)/(4\cdot10)\rceil = \lceil2.7\rceil = 3$ → 3 × 5 = 15 → $n$ = 12.25 + 8 + 15 = **35.25** symbols × 32.768 ms = **1,155.1 ms**.
</details>

**B3 — Symbol frequency step.** In SF2 at 125 kHz, symbols start every 31.25 kHz. What is the step at SF7?
<details><summary>Answer</summary>

$BW/2^{SF}$ = 125,000 / 128 ≈ **977 Hz** between consecutive symbol values. → [Symbols & SF](../Symbols_Spreading_Factor.md)
</details>

**B4 — Fair use.** A community network limits each device to 30 s of airtime per day. How many 14-byte uplinks is that at SF7, SF9 and SF12?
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

**B7 — Why 250 bps for DR0?** Data-rate tables list SF12/125 kHz at 250 bps, while $SF\cdot BW/2^{SF}\cdot4/5$ gives 293 bps. Explain.
<details><summary>Answer</summary>

At SF12/125 kHz **low-data-rate optimization** is on: the payload carries **SF − 2 = 10 bits per symbol** → $10\cdot125000/4096\cdot4/5 \approx 244$ bps ≈ **250 bps**. → [Bit rate](../Symbol_Time_Bit_Rate.md)
</details>

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Practice · sheet 12/12  
⬅️ [Energy consumption](../Energy_Consumption.md) · 🗺️ [LORA Overview](../LORA_Overview.md) · ➡️ [WAN Overview](../../LoRaWAN_MAC/WAN_Overview.md)
<!-- nav:end -->
