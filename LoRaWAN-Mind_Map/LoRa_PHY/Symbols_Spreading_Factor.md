# Symbols & Spreading Factor

*LORA · Book §3.1.1 · [p.22–23][b22] · 🎯 Core · 🧮 verified*

> **In one sentence:** Each chirp is a **symbol** that carries **SF bits**; there are **$2^{SF}$** possible symbols, which differ only by the **frequency at which the chirp starts**.

## The rule ([p.22][b22])

$$\text{Number of bits transmitted in a symbol} = \text{Spreading Factor}$$

- During emission, bits are grouped in packets of **SF bits**; each packet becomes **one of $2^{SF}$ symbols**.
- All symbols are the same chirp, **starting from a different frequency** that represents the packet of bits (then wrapping around to the bottom of the band).

## SF2 example — theoretical (Figure 11 · [p.23][b23])
868.1 MHz, 125 kHz, **2 bits per symbol → 4 symbols**, start frequencies spaced by $BW/2^{SF}$ = 125/4 = **31.25 kHz**:

| Symbol | Bits | Start frequency |
|---|---|---|
| 0 | 00 | 868,037,500 Hz |
| 1 | 01 | 868,068,750 Hz |
| 2 | 10 | 868,100,000 Hz |
| 3 | 11 | 868,131,250 Hz |


## SF10 example ([p.23][b23])
Bit stream `0101110001 1001000110 …` at **SF10** → groups of **10 bits** → **1,024** different symbols ($2^{10}$) → each group sent as one chirp (Figure 12).

## SF in numbers

| SF | Bits / symbol | Symbols = chips ($2^{SF}$) | Used by LoRaWAN |
|---|---|---|---|
| 5, 6 | 5, 6 | 32, 64 | ✗ (chip only) |
| 7 | 7 | 128 | ✓ |
| 8 | 8 | 256 | ✓ |
| 9 | 9 | 512 | ✓ |
| 10 | 10 | 1,024 | ✓ |
| 11 | 11 | 2,048 | ✓ |
| 12 | 12 | 4,096 | ✓ |

## ⚠️ Traps
- More bits per symbol at high SF does **not** mean a faster link: the symbol becomes **twice as long per SF step**, so the bit rate **drops** ([Symbol time & bit rate](./Symbol_Time_Bit_Rate.md)).
- SF is **not** a frequency: it is the number of bits per chirp (and $\log_2$ of the chips per symbol).

## 🚀 Beyond the book
- Bits are **Gray-coded**, **interleaved** and **whitened** before being mapped to symbols, so that a symbol decoded one step off costs only one bit error.
- With low-data-rate optimization (SF11/SF12 at 125 kHz), the payload carries **SF − 2** bits per symbol for robustness ([Time on Air](./Time_on_Air.md)).

## 🔗 Links
- ← [Chirp Spread Spectrum](./Chirp_Spread_Spectrum.md) · → [Symbol time & bit rate](./Symbol_Time_Bit_Rate.md)

<!-- refs:start -->

[b22]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=22 "Book, PDF p.22"
[b23]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=23 "Book, PDF p.23"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › The chirp · sheet 4/12  
⬅️ [Chirp Spread Spectrum (CSS)](Chirp_Spread_Spectrum.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [Symbol time & bit rate](Symbol_Time_Bit_Rate.md)
<!-- nav:end -->
