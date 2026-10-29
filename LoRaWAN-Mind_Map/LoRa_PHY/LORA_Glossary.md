# LORA Glossary — LoRa modulation (PHY)

*Every term of Book Ch. 3, compact.*

## 1 · Chirps and symbols — [§3.1–3.1.1 p.21–23][b21]
- **LoRa modulation** — spread spectrum with **chirps** instead of codes → **Chirp Spread Spectrum (CSS)**; spreads the signal over the selected bandwidth.
- **Chirp** — "Compressed High Intensity Radar Pulse": a symbol whose frequency **sweeps** linearly from $F_{ch}-BW/2$ to $F_{ch}+BW/2$.
- **Channel ($F_{channel}$)** — the **center frequency** of the transmission (e.g. 868.1 MHz).
- **Bandwidth (BW)** — the band occupied around the channel: 125, 250 or 500 kHz.
- **Spectrogram** — time–frequency graph used to show chirps.
- **Symbol** — one chirp; carries **SF bits**; one of **$2^{SF}$** possible forms.
- **Symbol value** — encoded by the chirp's **starting frequency** (it then wraps around).
- **Up-chirp / down-chirp** — rising / falling frequency sweep.

## 2 · Timing and rate — [§3.1.2–3.2 p.24–31][b24]
- **Spreading Factor (SF)** — bits per symbol (7 … 12 in LoRaWAN); **SF + 1 ⇒ ×2 symbol time**.
- **Chips per symbol** — $2^{SF}$.
- **$T_{symbol}$** — $2^{SF}/BW$: 1.024 ms (SF7) … 32.768 ms (SF12) at 125 kHz.
- **Symbol rate** — $BW/2^{SF}$.
- **Bit rate** — $SF\cdot BW/2^{SF}$: 6,836 bps (SF7) · 366 bps (SF12) at 125 kHz.
- **Coding Rate (CR)** — redundancy for error detection/correction: 4/5, 4/6, 4/7, 4/8 (parameter 1–4); **overhead ratio** 1.25 … 2.
- **LoRa modem calculator** — Semtech software (SX1272, SX1261/2) simulating ToA, bit rate, sensitivity.
- **PHY payload** — the LoRa data inside the LoRa frame.
- **Preamble** — synchronization symbols: **8 + 4.25** = 12.25 symbols in LoRaWAN.
- **Header** — optional (explicit mode) PHY header after the preamble.
- **CRC** — frame integrity check at the end of the frame.
- **Time on Air (ToA)** — duration of the whole LoRa frame: $n_{symbol}\cdot T_{symbol}$.
- **H** — 0 when the header is enabled, 1 otherwise. **DE** — 1 when low-data-rate optimization is enabled.
- **LoRaWAN header** — ≈ **13 bytes** of LoRaWAN fields added around the user data.
- **Duty cycle** — EU rule: transmit **≤ 1 %** of the time in each sub-band (863–868 MHz, 868–868.6 MHz).
- **Fair-use policy** — network limit, e.g. TTN: **30 s uplink airtime and 10 downlinks per day per node**.

## 3 · Modem — [§3.3–3.4 p.31–36][b31]
- **symbol(t)** — baseband chirp produced by the chirp modulator from index n.
- **channel(t)** — local-oscillator signal at $f_{channel}$ that shifts the chirp around the channel.
- **lora(t)** — the transmitted RF signal.
- **down(t)** — reference **down-chirp** used to de-chirp.
- **demod(t)** — de-chirped signal: a tone whose **frequency is an image of n**; an **FFT** recovers n.
- **Symbol index n** — 0 … $2^{SF}-1$ (0 … 4,095 at SF12).
- **SDR (Software Defined Radio)** — e.g. **ADALM-PLUTO**, driven by **SDRangel**.
- **Sync symbols** — 4.25 symbols after the preamble: 2 up-chirps + 2.25 down-chirps.

## 4 · Energy — [§3.5 p.36][b36]
- **Consumption factors** — payload size, SF, collisions (retransmissions), acknowledgement requests, duty cycle, transmit power, standby power.
- **Battery life** — several years for typical LoRaWAN devices.

<!-- refs:start -->

[b21]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=21 "Book, PDF p.21"
[b24]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=24 "Book, PDF p.24"
[b31]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=31 "Book, PDF p.31"
[b36]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=36 "Book, PDF p.36"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › 📖 Study guide · sheet 2/12  
⬅️ [LORA Overview](LORA_Overview.md) · ➡️ [Chirp Spread Spectrum (CSS)](Chirp_Spread_Spectrum.md)
<!-- nav:end -->
