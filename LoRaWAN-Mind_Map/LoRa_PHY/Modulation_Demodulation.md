# Modulation & Demodulation (Matlab model and a real frame)

*LORA · Book §3.3.2–3.4 · [p.32–36][b32] · 🎯 Core*

> **In one sentence:** The modulator turns a **symbol index n** into a chirp starting at a frequency proportional to n and shifts it to the channel; the demodulator brings it back to baseband, **multiplies it by a down-chirp** — which turns the sweep into a **constant tone whose frequency reveals n** — and an **FFT** finds that tone.

## Modulation (Figure 22 · [p.32][b32])
```
 symbol index n ──► [ Chirp modulator ] ──► symbol(t) ──►(×)──► lora(t)
                                                          ▲
                                     channel(t): local oscillator at f_channel
```
- Simulated with **SF12, BW125**: **$2^{12}$ = 4,096** symbols (n = 0 … 4,095), each = **12 bits**, $T_{symbol}$ = **32.768 ms**.
- Figure 23 ([p.33][b33]): spectrograms of symbol(t) for **n = 0, 1024, 2048, 3072** → the chirp starts **¼, ½, ¾ of the way up** the band and wraps around.

## Demodulation (Figure 24 · [p.33][b33])
```
 lora(t) ──(×)──► symbol(t) ──(×)──► demod(t) ──► [ Filter, FFT ] ──► symbol index n → 12 bits
           ▲                   ▲
   channel(t) (back to base-band)   down(t) = down-chirp
```
1. **Shift** lora(t) to **baseband** (mix with channel(t)).
2. **Multiply** by **down(t)**, a **down-chirp**: the frequency sweep cancels and demod(t) becomes a **single frequency**, an **image of n** (Figure 25, n = 1024 and 2048).
3. **Filter + FFT** → the peak position gives **n** → the 12 bits.
- Figure 26 ([p.35][b35]): 12 random symbols (153, 4012, 2122, 251, 947, 3050, 21, 1555, 2954, 84, 454, 812) → demod(t) shows a **staircase of constant tones**, one per symbol.

## A real LoRa frame on an SDR (§3.4 · [p.35–36][b35])

| Parameter | Value |
|---|---|
| Channel | 868.1 MHz |
| Spreading Factor | 12 |
| Bandwidth | 125 kHz |
| Coding Rate | 1 (4/5) |
| Preamble | 8 symbols |
| LoRa PHY payload | "HELLO" |

- Receiver: **ADALM-PLUTO** (Analog Devices **SDR — Software Defined Radio**), driven by **SDRangel**.
- The spectrogram (Figure 28) shows **8 up-chirps** (preamble) **+ 4.25 synchronization symbols** (**2 up-chirps + 2.25 down-chirps**) marking the start of the frame, then the payload chirps. Figure 29: the spectrum around 868.1 MHz.

## ⚠️ Traps
- The symbol index comes from an **FFT** of the de-chirped signal ([p.33][b33]).
- n ranges over **0 … 4,095** at SF12 (4,096 values).
- "HELLO" here is a raw **LoRa** frame, **not** a LoRaWAN frame (no LoRaWAN header, no encryption).

## 🚀 Beyond the book
- De-chirping + FFT is why LoRa receivers are cheap: the hard work is an FFT of size $2^{SF}$.
- The 2 up-chirps after the preamble carry the **sync word** (0x34 for public LoRaWAN networks, 0x12 for private ones); a receiver ignores frames with another sync word.

## 🔗 Links
- ← [Duty cycle & fair use](./Duty_Cycle_Fair_Use.md) · → [Energy consumption](./Energy_Consumption.md) · related: [Chirp Spread Spectrum](./Chirp_Spread_Spectrum.md)

<!-- refs:start -->

[b32]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=32 "Book, PDF p.32"
[b33]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=33 "Book, PDF p.33"
[b35]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=35 "Book, PDF p.35"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Inside the modem · sheet 10/12  
⬅️ [Duty cycle & fair-use policies](Duty_Cycle_Fair_Use.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [Energy consumption](Energy_Consumption.md)
<!-- nav:end -->
