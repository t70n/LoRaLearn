# Subject 3 — Self-Test Answers: LoRa Modulation (PHY)

*Questions: [LORA-SelfTest-Questions.md](LORA-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful. All numbers re-computed (BW 125 kHz, CR 4/5, preamble 8).*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. Chirps and Symbols
📖 Review: [LORA Overview](../LoRaWAN-Mind_Map/LoRa_PHY/LORA_Overview.md) · [Chirp Spread Spectrum](../LoRaWAN-Mind_Map/LoRa_PHY/Chirp_Spread_Spectrum.md) · [Symbols & SF](../LoRaWAN-Mind_Map/LoRa_PHY/Symbols_Spreading_Factor.md)

### LORA-ST-01
**Compressed High Intensity Radar Pulse** — a symbol borrowed from radar. LoRa is **spread spectrum with chirps instead of codes**: **Chirp Spread Spectrum** [p.21][b21].

### LORA-ST-02
Start = $F_{ch}-BW/2$, end = $F_{ch}+BW/2$: the chirp sweeps the **whole bandwidth** around the channel's center frequency [p.21][b21].

### LORA-ST-03
868,100,000 ∓ 62,500 → **868,037,500 Hz** to **868,162,500 Hz** [p.22][b22].

### LORA-ST-04
**SF bits** per symbol; **$2^{SF}$** different symbols [p.22][b22].

### LORA-ST-05
Only the **frequency at which the chirp starts**; the chirp then wraps around within the band [p.22][b22].

### LORA-ST-06
**1,024** symbols ($2^{10}$). Bits are grouped by **10**; each group is sent as **one chirp** whose start frequency encodes its value [p.23][b23].

### LORA-ST-07
Step = $BW/2^{SF}$ = **31.25 kHz**: **868.0375 · 868.06875 · 868.1 · 868.13125 MHz** for 00, 01, 10, 11 [p.23][b23].

---

## 2. Symbol Time and Bit Rate
📖 Review: [Symbol time & bit rate](../LoRaWAN-Mind_Map/LoRa_PHY/Symbol_Time_Bit_Rate.md)

### LORA-ST-08
$T_{symbol}=2^{SF}/BW$: SF7 → **1.024 ms**, SF12 → **32.768 ms** [p.24][b24].

### LORA-ST-09
SF + 1 → $T_{symbol}$ **× 2**; BW × 2 → $T_{symbol}$ **÷ 2** [p.24][b24].

### LORA-ST-10
$R_b = SF\cdot BW/2^{SF}$: SF7 → **6,836 bps**, SF12 → **366 bps** [p.25][b25].

### LORA-ST-11
The SF12 symbol lasts **32 ×** longer ($2^5$) but carries only **12/7** as many bits → the bit rate falls by ≈ **19** [p.24–25][b24].

---

## 3. Coding Rate and Time on Air
📖 Review: [Coding Rate](../LoRaWAN-Mind_Map/LoRa_PHY/Coding_Rate.md) · [Time on Air](../LoRaWAN-Mind_Map/LoRa_PHY/Time_on_Air.md) · [Throughput chain](../LoRaWAN-Mind_Map/LoRa_PHY/Throughput_Chain.md)

### LORA-ST-12
A ratio that **adds redundant bits** for error detection and correction: with 4/(4+n), 4+n bits are sent for 4 useful ones. Overhead ratio **1.25** (4/5) and **2** (4/8) [p.25–26][b25].

### LORA-ST-13
6,836 / 1.25 = **5,469 bps** (SF7) · 366 / 1.25 = **293 bps** (SF12) — matching the datasheet's Table 13 [p.26][b26].

### LORA-ST-14
A small **Semtech** program that simulates a LoRa transmission from its parameters (SF, BW, CR, preamble, payload, header, CRC). It outputs the **Time on Air**, symbol time, **equivalent bit rate**, link budget and **receiver sensitivity** [p.26–28][b26].

### LORA-ST-15
**Preamble** (synchronization) + optional **header** + **PHY payload** + **CRC**. The Time on Air is the duration of the **whole frame**: $n_{symbol}\cdot T_{symbol}$ [p.24–27][b24].

### LORA-ST-16
**H** = header: **0 when enabled** (LoRaWAN). **DE** = low-data-rate optimization: **0** at SF7. **CR** = coding rate index: **1** for 4/5 [p.31][b31].

### LORA-ST-17
$n=(8+4.25)+8+\lceil(8\cdot14-28+28+16)/28\rceil\cdot5=12.25+8+5\cdot5=$ **45.25** symbols × 1.024 ms = **46.3 ms** [p.31–32][b31].

### LORA-ST-18
**25.85 ms** (SF7) and **827.39 ms** (SF12) → 8 / 25.85 ms = **309.3 bps** and 8 / 827.39 ms ≈ **9.6 bps** [p.28][b28].

### LORA-ST-19
Usually **13 bytes** of LoRaWAN header → a 1-byte reading travels in a **14-byte** PHY payload ("payload size: 14 bytes" in the gateway log) [p.29–30][b29].

### LORA-ST-20
**46.3 ms → 172.7 bps** at SF7; **1,155.1 ms → 6.9 bps** at SF12 [p.30][b30].

---

## 4. Duty Cycle and Fair Use
📖 Review: [Duty cycle & fair use](../LoRaWAN-Mind_Map/LoRa_PHY/Duty_Cycle_Fair_Use.md)

### LORA-ST-21
In the European 868 MHz band a device transmits **no more than 1 % of the time** (per sub-band): after transmitting for 1, stay quiet for 99. 99 × 46.3 ms = **4.58 s** [p.30][b30].

### LORA-ST-22
172.7 / 100 = **1.73 bps** (SF7) · 6.9 / 100 = **0.07 bps** (SF12) [p.30][b30].

### LORA-ST-23
**Yes.** The 1 % applies **per sub-band**: 867.1 MHz is in **863–868 MHz**, 868.1 MHz in **868–868.6 MHz**, each with its own budget [p.31][b31].

### LORA-ST-24
Community edition: **30 s of uplink airtime per day per node** and **10 downlink messages per day per node**; not applicable to private networks [p.31][b31].

### LORA-ST-25
30 s / 46.3 ms ≈ **647** at SF7 · 30 s / 1,155.1 ms ≈ **25** at SF12.
**Trap:** the limit is **airtime**, not a number of messages.

---

## 5. Inside the Modem and Energy
📖 Review: [Modulation & demodulation](../LoRaWAN-Mind_Map/LoRa_PHY/Modulation_Demodulation.md) · [Energy consumption](../LoRaWAN-Mind_Map/LoRa_PHY/Energy_Consumption.md)

### LORA-ST-26
**Symbol index n → chirp modulator → symbol(t)**, mixed with **channel(t)** from a local oscillator at $f_{channel}$ → **lora(t)** shifted around the channel [p.32][b32].

### LORA-ST-27
(1) **Shift** lora(t) back to **baseband**; (2) **multiply by a down-chirp** down(t): the sweep cancels and demod(t) becomes a **constant tone whose frequency is an image of n**; (3) **filter + FFT** → the peak gives **n**, hence the SF bits [p.33][b33].

### LORA-ST-28
**8 up-chirps** (the preamble) followed by **4.25 synchronization symbols**: **2 up-chirps and 2.25 down-chirps** marking the start of the frame [p.35][b35].

### LORA-ST-29
Payload size · **Spreading Factor** · collisions (retransmissions) · acknowledgement requests · duty cycle · **transmit power** · standby consumption between transmissions [p.36][b36].

### LORA-ST-30
**Time on Air** and **transmit power** [p.71][b71]. Lowering PT works only with enough **margin** at the gateway; lowering SF **halves the ToA** per step but **worsens the sensitivity** (−137 → −123 dBm from SF12 to SF7): both shrink the range.

### LORA-ST-31
⭐ At SF11/SF12 with 125 kHz, **low-data-rate optimization** is on: each payload symbol carries **SF − 2 bits**. $10\cdot125000/4096\cdot4/5\approx244$ bps ≈ **250 bps** (DR1: 440 bps).

### LORA-ST-32
⭐ Symbols longer than **16 ms** are sensitive to clock drift; LDRO makes each symbol more robust by carrying 2 fewer bits. In the formula the denominator becomes $4(SF-2)$: a 14-byte frame at SF12 needs **35.25** symbols → 1,155.1 ms [p.31][b31].

### LORA-ST-33
⭐ They carry the **sync word** (0x34 for public LoRaWAN networks, 0x12 for private ones) so receivers ignore other networks' frames. **Downlinks use inverted IQ** so **devices don't hear each other's uplinks** and **gateways don't hear other gateways' downlinks**.

### LORA-ST-34
⭐ 1 % of an hour = **36 s** → 36 / 1.155 ≈ **31** frames per sub-band. To send more: use **another sub-band**, a **lower SF** (via ADR, if the link allows), or **pack more data per frame**.

---

## 6. Multiple Choice
📖 Review: [LORA Overview](../LoRaWAN-Mind_Map/LoRa_PHY/LORA_Overview.md)

### LORA-MC-01
**Key:** A F · B T · C T · D T
- **A — False.** The chirp always spans **BW**; SF changes its **duration** [p.24][b24].
- **B, C — True.** $T_{symbol}=2^{SF}/BW$, $R_b=SF\cdot BW/2^{SF}$ [p.24–25][b24].
- **D — True.** [p.22][b22].

### LORA-MC-02
**Key:** A T · B T · C F · D T
- **A, B — True.** Gateway measurements, Figure 21 [p.30][b30].
- **C — False.** **8 + 4.25 = 12.25** symbols [p.82][b82].
- **D — True.** 1,155.1 / 46.3 ≈ 25.

### LORA-MC-03
**Key:** A T · B T · C F · D T
- **A — True.** 863–868 and 868–868.6 MHz are separate [p.31][b31].
- **B — True.** 1 on, 99 off [p.30][b30].
- **C — False.** TTN limits **airtime**: 30 **seconds** per day [p.31][b31].
- **D — True.** [p.31][b31].

### LORA-MC-04
**Key:** A T · B T · C F · D T
- **A — True.** Overhead ratio 2 [p.25][b25].
- **B — True.** CR = 1…4 for 4/5…4/8 [p.31][b31].
- **C — False.** CR adds redundancy against errors; the **SNR threshold** is set by the **SF** (Table 10).
- **D — True.** [p.26][b26].

<!-- refs:start -->

[b21]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=21 "Book, PDF p.21"
[b22]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=22 "Book, PDF p.22"
[b23]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=23 "Book, PDF p.23"
[b24]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=24 "Book, PDF p.24"
[b25]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"
[b26]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=26 "Book, PDF p.26"
[b28]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=28 "Book, PDF p.28"
[b29]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=29 "Book, PDF p.29"
[b30]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"
[b31]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=31 "Book, PDF p.31"
[b32]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=32 "Book, PDF p.32"
[b33]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=33 "Book, PDF p.33"
[b35]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=35 "Book, PDF p.35"
[b36]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=36 "Book, PDF p.36"
[b71]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"
[b82]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"

<!-- refs:end -->
