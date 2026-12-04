# Subject 3 — LoRa Modulation, the Physical Layer (Overview & Study Guide)

*Source: Book Ch. 3 "LoRa modulation (physical layer)" (§3.1–3.5, [p.21–36][b21]) · p. = PDF page*

> **One sentence:** LoRa sends **chirps** (frequency sweeps across the bandwidth) whose **starting frequency encodes SF bits**; the **Spreading Factor** sets both the **robustness** (decoding below the noise) and the **cost** — each SF step **doubles the symbol time** — so the real user throughput falls from **6,836 bps** (SF7 raw) to **1.73 bps** once coding rate, PHY overhead, the 13-byte LoRaWAN header and the **1 % duty cycle** are counted.

## The storyline

```
 CHIRP = Compressed High Intensity Radar Pulse: sweep from Fch − BW/2 to Fch + BW/2
 SYMBOL: 1 chirp = SF bits · 2^SF possible symbols · value = START FREQUENCY (wraps around)
 SPEED
   Tsym = 2^SF / BW   (SF7 1.024 ms … SF12 32.768 ms at 125 kHz)  → each SF step ×2
   Rb = SF · BW / 2^SF  (SF7 6,836 bps · SF12 366 bps)
   × CR 4/(4+n): 4/5 → ÷1.25 (5,469 / 293 bps)
 FRAME: preamble (8 + 4.25) + header + PHY payload + CRC  → TIME ON AIR = n_symbol × Tsym
   n_symbol formula (payload, SF, H, DE, CR) → 14 bytes: 46.3 ms (SF7), 1,155 ms (SF12)
 USER THROUGHPUT CHAIN (1 byte): 309 bps (PHY) → 172.7 bps (LoRaWAN, 14 B) → 1.73 bps (1 % duty cycle)
 RULES: EU868 duty cycle 1 % PER SUB-BAND · network fair use (TTN: 30 s/day, 10 downlinks/day)
 MODEM: chirp × local oscillator → lora(t) | de-chirp × down(t) → FFT → index n → SF bits
   real frame on an SDR: 8 up-chirps + 2 up + 2.25 down (sync) + payload
 ENERGY: payload, SF, collisions, ACKs, duty cycle, TX power, standby → years on battery
```

## Table of contents

| Section | Sheets |
|---|---|
| **The chirp** | [Chirp Spread Spectrum](./Chirp_Spread_Spectrum.md) · [Symbols & Spreading Factor](./Symbols_Spreading_Factor.md) |
| **Speed** | [Symbol time & bit rate](./Symbol_Time_Bit_Rate.md) · [Coding Rate](./Coding_Rate.md) · [Time on Air](./Time_on_Air.md) · [Throughput chain](./Throughput_Chain.md) |
| **Rules of the air** | [Duty cycle & fair use](./Duty_Cycle_Fair_Use.md) |
| **Inside the modem** | [Modulation & demodulation](./Modulation_Demodulation.md) · [Energy consumption](./Energy_Consumption.md) |
| **Practice** | [LORA exercises](./Self_Test/LORA_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/LORA-SelfTest-Questions.md) |

## Formula sheet

| Formula | Meaning |
|---|---|
| $f_{start}=F_{ch}-\frac{BW}{2}$, $f_{end}=F_{ch}+\frac{BW}{2}$ | chirp sweep |
| bits per symbol = SF · symbols = $2^{SF}$ | one chirp carries SF bits |
| $T_{symbol}=\dfrac{2^{SF}}{BW}$ · $F_{symbol}=\dfrac{BW}{2^{SF}}$ | symbol time and symbol rate |
| $R_b = SF\cdot\dfrac{BW}{2^{SF}}$ · with coding: $\times\dfrac{4}{4+CR}$ | bit rate |
| $ToA = n_{symbol}\cdot T_{symbol}$ | Time on Air |
| $n_{symbol}=(n_{preamble}+4.25)+8+\max\left(\left\lceil\dfrac{8PL-4SF+28+16-20H}{4(SF-2DE)}\right\rceil(CR+4),0\right)$ | symbols in a frame |
| silence ≥ 99 × ToA (1 % duty cycle) | EU868 rule per sub-band |

## The chapter's numbers (all re-computed ✅)

| | SF7 / 125 kHz | SF12 / 125 kHz |
|---|---|---|
| $T_{symbol}$ | 1.024 ms | 32.768 ms |
| Raw bit rate | 6,836 bps | 366 bps |
| With CR 4/5 | 5,469 bps | 293 bps |
| ToA, 1-byte PHY payload | 25.85 ms | 827.39 ms |
| PHY payload rate (1 byte) | 309.3 bps | 9.6 bps |
| ToA, LoRaWAN 13 + 1 bytes | **46.3 ms** | **1,155.1 ms** |
| User data rate | 172.7 bps | 6.9 bps |
| With 1 % duty cycle | **1.73 bps** | **0.07 bps** |
| Silence after one frame | 4.58 s | 114 s |

## Take-home messages
1. A chirp sweeps the **whole bandwidth**; the information is the **starting frequency** ([p.21–22][b21]).
2. **SF = bits per symbol**, and **$2^{SF}$** distinct symbols exist ([p.22][b22]).
3. **SF + 1 ⇒ symbol time × 2**; **BW × 2 ⇒ symbol time ÷ 2** ([p.24][b24]).
4. Higher SF ⇒ **lower bit rate** but **better robustness** (lower SNR needed) ([p.25][b25]).
5. **Coding rate** adds redundancy: 4/5 costs 25 % ([p.25–26][b25]).
6. **Time on Air** counts preamble, header, payload and CRC; LoRaWAN adds a **13-byte** header ([p.27–29][b27]).
7. In EU868 every device must stay silent **99 × its ToA** (1 % per sub-band) ([p.30–31][b30]).
8. Demodulation: **multiply by a down-chirp, then FFT** → the peak gives the symbol index ([p.33][b33]).
9. Energy is driven by **Time on Air** and **TX power** ([p.36][b36], [§4.8.4 p.71][b71]).

## ⚠️ Traps
- SF increases **time**, not **bandwidth**: the chirp always occupies BW.
- "Bit rate" has several meanings: **raw**, **with CR**, **PHY payload**, **user data**, **with duty cycle** — always say which.
- The 1 % duty cycle is a **European regulation**, applied **per sub-band** (863–868 and 868–868.6 MHz are separate).
- In the ToA formula, **CR is 1–4** (for 4/5–4/8), **H = 0 when the header is ON**, **DE = 1** for low-data-rate optimization.

## 🚀 For advanced users
- **Low Data Rate Optimization (DE = 1)** is mandatory when $T_{symbol} > 16$ ms, i.e. **SF11 and SF12 at 125 kHz**: the payload then carries **SF − 2 bits per symbol**. That is why the Regional Parameters list **250 bps** (not 293) for DR0 and **440 bps** for DR1.
- The 4.25 sync symbols = **2 network-sync-word up-chirps** (0x34 public LoRaWAN, 0x12 private) + **2.25 down-chirps** (start-of-frame delimiter).
- **Downlinks use inverted IQ** (reversed chirps) so that devices do not hear each other and gateways do not hear each other.

## 🔗 Neighbours
← [RADIO Overview](../Radio/RADIO_Overview.md) · → [WAN Overview](../LoRaWAN_MAC/WAN_Overview.md) · [Formula sheet](../Formula_Sheet.md)

<!-- refs:start -->

[b21]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=21 "Book, PDF p.21"
[b22]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=22 "Book, PDF p.22"
[b24]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=24 "Book, PDF p.24"
[b25]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"
[b27]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=27 "Book, PDF p.27"
[b30]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"
[b33]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=33 "Book, PDF p.33"
[b36]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=36 "Book, PDF p.36"
[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › 📖 Study guide · sheet 1/12  
⬅️ [RADIO exercises](../Radio/Self_Test/RADIO_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [LORA Glossary](LORA_Glossary.md)
<!-- nav:end -->
