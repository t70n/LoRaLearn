# Decibels: dB & dBm

*RADIO · Book §2.1.1–2.1.2 · [p.16–17][b16] · 🎯 Core · 🧮 verified*

> **In one sentence:** Radio powers range from watts to a "billionth of a billionth" of a watt, so we use the **decibel**: **dB** for a **ratio** (gain or loss), **dBm** for an **absolute power** relative to **1 mW** — and every chain of gains and losses becomes a simple **sum**.

## dB — a ratio between two powers ([p.16][b16])
$$\text{Power ratio (dB)} = 10\cdot\log_{10}\!\left(\frac{P_R}{P_T}\right)\qquad \frac{P_R}{P_T}=10^{\text{dB}/10}$$
- **Negative** → **attenuation**; **positive** → **gain**.
- Why: ratios range from ≈ 1 (cable) to huge (amplifier) or tiny (air: "billionth of a billionth"); multiplying block gains is inconvenient → in dB we only **add and subtract**.

| Power ratio in dB | Power ratio |
|---|---|
| +10 dB | × 10 |
| +3 dB | × ≈ 2 |
| 0 dB | equality |
| −3 dB | ÷ ≈ 2 |
| −10 dB | ÷ 10 |

🧮 **Exercise (p.16–17):** a cable has a gain of **−6 dB** → $P_R/P_T = 10^{-0.6} \approx$ **0.25** → attenuation (negative dB, ratio < 1). Mental check: −3 dB −3 dB = ÷2 ÷2 = ÷4.

## dBm — a power compared with 1 mW ([p.17][b17])
$$P_{dBm}=10\cdot\log_{10}\!\left(\frac{P_W}{0.001}\right)\qquad P_W = 0.001\cdot10^{P_{dBm}/10}$$

| Power in dBm | Power in mW |
|---|---|
| 10 dBm | 10 mW |
| +3 dBm | 2 mW |
| 0 dBm | 1 mW |
| −3 dBm | 0.5 mW |
| −10 dBm | 0.1 mW |

🧮 **Exercise (p.17):** walkie-talkie of **2 W**: 1 mW × 10 × 10 × 10 × 2 → 0 + 10 + 10 + 10 + 3 = **33 dBm**.

## Values worth knowing
**14 dBm = 25 mW** (EU868 maximum, [p.18][b18]) · 20 dBm = 100 mW · 22 dBm ≈ 158 mW (SX1262 max) · −120 dBm = 10⁻¹⁵ mW (a typical LoRa signal at the gateway).

## ⚠️ Traps
- **dB + dB = dB; dBm + dB = dBm; dBm + dBm = meaningless** (to add two powers, convert to mW first).
- "+3 dB = ×2" is **approximate** (×1.995); "+10 dB = ×10" is exact.
- Halving the power is **−3 dB**, not −50 dB.

## 🔗 Links
- → [RSSI, sensitivity & SNR](./RSSI_SNR_Sensitivity.md) · [Link budget](./Link_Budget.md) · [Formula sheet](../Formula_Sheet.md)

<!-- refs:start -->

[b16]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=16 "Book, PDF p.16"
[b17]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=17 "Book, PDF p.17"
[b18]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **2 · Radio fundamentals (Ch. 2)** › Units · sheet 3/8  
⬅️ [RADIO Glossary](RADIO_Glossary.md) · 🗺️ [RADIO Overview](RADIO_Overview.md) · ➡️ [RSSI, sensitivity & SNR](RSSI_SNR_Sensitivity.md)
<!-- nav:end -->
