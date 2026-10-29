# RADIO — Exercises (answers hidden: click ▸ to reveal)

*Part A = the book's exercises (Ch. 2), worked · Part B = extra calculations · every number re-computed by a short script*

---

## Part A — The book's exercises

**A1 — dB to ratio ([p.16–17][b16]).** A cable has a gain of −6 dB. What is $P_R/P_T$? Gain or attenuation?
<details><summary>Answer</summary>

$10^{-6/10} = 10^{-0.6} \approx$ **0.25** → **attenuation** (negative dB; ratio < 1). Shortcut: −3 −3 dB = ÷2 ÷2. → [Decibels](../Decibels_dB_dBm.md)
</details>

**A2 — Watts to dBm ([p.17][b17]).** A walkie-talkie transmits 2 W. Express it in dBm.
<details><summary>Answer</summary>

2 W = 1 mW × 10 × 10 × 10 × 2 → 0 + 10 + 10 + 10 + 3 = **33 dBm** (exactly 33.01 dBm).
</details>

**A3 — Will it be received? ([p.18][b18])** 13 dBm transmitter, 2 dB antennas on both sides, 60 dB air loss, sensitivity −80 dBm.
<details><summary>Answer</summary>

PR = 13 + 2 − 60 + 2 = **−43 dBm** > −80 dBm → **yes**. Link budget = 13 + 80 = **93 dB** ([p.19][b19]). → [Link budget](../Link_Budget.md)
</details>

**A4 — Theoretical range ([p.19][b19]).** Compute the theoretical distance at 868 MHz for 157 dB and 170 dB.
<details><summary>Answer</summary>

$D=\sqrt{10^{15.7}/(1755\cdot868^2)} \approx$ **1,946 km** · $\sqrt{10^{17}/(1755\cdot868^2)}\approx$ **8,696 km**. → [Path loss & range](../Path_Loss_Range.md)
</details>

**A5 — Datasheet check ([p.20][b20]).** From the SX1262 features, recover the 170 dB link budget, then its value in Europe.
<details><summary>Answer</summary>

22 dBm − (−148 dBm) = **170 dB**; EU868 cap 14 dBm → 14 + 148 = **162 dB**. → [Datasheet](../Transceiver_Datasheet.md)
</details>

---

## Part B — Extra calculations

**B1 — Conversions.** Convert 25 mW, 100 mW and 0.5 mW to dBm; convert −120 dBm to mW.
<details><summary>Answer</summary>

25 mW → $10\log_{10}25 \approx$ **14 dBm** · 100 mW → **20 dBm** · 0.5 mW → **−3 dBm** · −120 dBm → $10^{-12}$ mW = **1 fW** (10⁻¹⁵ W).
</details>

**B2 — Chain of blocks.** A gateway receives −110 dBm, then a 3 dB cable loss, then a +20 dB LNA. Power at the LNA output?
<details><summary>Answer</summary>

−110 − 3 + 20 = **−93 dBm** — in dB/dBm you only add and subtract.
</details>

**B3 — Range of the 93 dB link.** With the formula of §2.2, what free-space distance does a 93 dB budget allow at 868 MHz?
<details><summary>Answer</summary>

$\sqrt{10^{9.3}/(1755\cdot868^2)} \approx$ **1.2 km**.
</details>

**B4 — Doubling the distance.** In free space, how many dB of extra budget are needed to double the range? To reach 10× farther?
<details><summary>Answer</summary>

Loss ∝ D² → ×2 distance = $10\log_{10}4 \approx$ **+6 dB**; ×10 = **+20 dB**.
</details>

**B5 — Which SF?** A device is heard at the gateway with SNR = −13 dB. Which SFs can still demodulate it (Table 10)?
<details><summary>Answer</summary>

The minimum SNR must be ≤ −13 dB: **SF10 (−15), SF11 (−17.5), SF12 (−20)**. SF9 (−12.5 dB) is just short. → [SF–SNR table](../Transceiver_Datasheet.md)
</details>

**B6 — ⭐ Sensitivity from first principles.** Using $S=-174+10\log_{10}BW+NF+SNR_{min}$ with NF = 6 dB, compute the SF7 and SF12 sensitivities at 125 kHz and compare with Table 21.
<details><summary>Answer</summary>

$10\log_{10}125000 \approx 51$ → SF7: −174 + 51 + 6 − 7.5 ≈ **−124.5 dBm** (Table 21: −123) · SF12: −174 + 51 + 6 − 20 ≈ **−137 dBm** (Table 21: −137) ✓.
</details>

<!-- refs:start -->

[b16]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=16 "Book, PDF p.16"
[b17]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=17 "Book, PDF p.17"
[b18]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"
[b19]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=19 "Book, PDF p.19"
[b20]: ../../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=20 "Book, PDF p.20"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › Practice · sheet 8/8  
⬅️ [SX1262 features & the SF–SNR table](../Transceiver_Datasheet.md) · 🗺️ [RADIO Overview](../RADIO_Overview.md) · ➡️ [LORA Overview](../../LoRa_PHY/LORA_Overview.md)
<!-- nav:end -->
