# Chirp Spread Spectrum (CSS)

*LORA · Book §3.1–3.1.1 · [p.21–22][b21] · 🎯 Core · 🧮 verified*

> **In one sentence:** LoRa replaces spreading codes by **chirps** — symbols whose frequency **sweeps across the whole channel bandwidth**, from $F_{ch}-BW/2$ to $F_{ch}+BW/2$ — keeping the goal of spread spectrum: **several transmissions at the same time on the same channel**.

## Why "chirp"? ([p.21][b21])
- **Chirp = Compressed High Intensity Radar Pulse**: the symbol comes from **radar** technology.
- Like any spread spectrum, CSS **spreads the spectrum over the selected bandwidth**.

## Frequency occupation (Figure 9 · [p.21][b21])
- **Channel** $F_{channel}$ = the **center frequency**.
- **Bandwidth** = the band occupied around it.
- **Start** $=F_{channel}-\dfrac{BW}{2}$ · **End** $=F_{channel}+\dfrac{BW}{2}$

🧮 **Exercise ([p.22][b22]):** channel **868.1 MHz**, BW **125 kHz** →
- start = 868,100,000 − 62,500 = **868,037,500 Hz**
- end = 868,100,000 + 62,500 = **868,162,500 Hz**

## Seeing chirps: the spectrogram (Figure 10 · [p.22][b22])
A **time–frequency** graph: each symbol is a **ramp** in frequency from 868.0375 to 868.1625 MHz. Figure 13 ([p.23][b23]) shows a real LoRa transmission captured with an **ADALM-PLUTO** SDR.

## ⚠️ Traps
- A chirp always uses the **full bandwidth**; changing SF changes its **duration**, not its width.
- The **channel frequency** is the **center**, not the start of the sweep.

## 🚀 Beyond the book
- **Uplinks use up-chirps; downlinks use inverted IQ** (the receiver sees down-chirps), so gateways ignore other gateways' downlinks and devices ignore other devices' uplinks.
- CSS is very resistant to **Doppler** and to narrow-band interference; a frequency offset just shifts the decoded symbol slightly (handled by the preamble synchronization).

## 🔗 Links
- ← [Spreading codes (CDMA)](../IoT_LPWAN/Spreading_Codes_CDMA.md) · → [Symbols & Spreading Factor](./Symbols_Spreading_Factor.md)

<!-- refs:start -->

[b21]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=21 "Book, PDF p.21"
[b22]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=22 "Book, PDF p.22"
[b23]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=23 "Book, PDF p.23"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › The chirp · sheet 3/12  
⬅️ [LORA Glossary](LORA_Glossary.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [Symbols & Spreading Factor](Symbols_Spreading_Factor.md)
<!-- nav:end -->
