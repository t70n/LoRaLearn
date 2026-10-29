# IOT Glossary — IoT, LPWAN & medium sharing

*Every term of Book Ch. 1, compact. Links open the book at the PDF page.*

## 1 · The IoT device — [§1.1.1 p.10][b10]
- **M2M (Machine-to-Machine)** — wired or wireless technologies that let systems **exchange information automatically, without human intervention**.
- **IoT (Internet of Things)** — a **wider vision of M2M**: devices come not only from industry but also from **common public use**.
- **Embedded system (IoT)** — electronic system with **low power consumption, low computing power, small size, low price**.
- **IoT end-device** — an embedded system that also **communicates data over a wireless network**.

## 2 · Wireless protocols — [§1.1.2 p.11][b11]
- **Range / bandwidth chart** — classic way to compare IoT protocols; it **does not show power consumption**.
- **NFC** — very short range, very low power: **runs without energy storage**. Uses 13.56 MHz.
- **Zigbee, Bluetooth, Wi-Fi** — short range, medium-to-high bandwidth (2.4 GHz family).
- **2G / 3G / 4G / 5G** — cellular: long range, high bandwidth, higher power.
- **LPWAN (Low Power Wide Area Network)** — low bandwidth, long range, very low power: **NB-IoT, LTE-M, Sigfox, LoRaWAN**.
- **NB-IoT / LTE-M** — cellular LPWANs (LTE-M = LTE Cat M1).
- **Sigfox, LoRaWAN** — "**extremely long range and extremely low power**" LPWANs.
- **LoRaWAN (Long Range Wide Area Network)** — long-range standard with a **low data rate** and **low power** needs.

## 3 · Frequency bands — [§1.1.3 p.11–12][b11]
- **Free (ISM) band** — usable **without authorization** and **free of charge** (rules on power and duty cycle still apply).
- **13.56 MHz** — RFID, NFC · **433 MHz** — walkie-talkie, remote control, LoRa · **868 MHz** — Sigfox, LoRa · **2.4 GHz** — Wi-Fi, Bluetooth, Zigbee, LoRa · **5 GHz** — Wi-Fi.
- **LoRaWAN in Europe** — **868 MHz band only** (LoRa itself can also use 433 MHz and 2.4 GHz).

## 4 · Sharing the medium — [§1.2 p.12][b12]
- **Medium** — the air: shared by all wireless transmitters.
- **Frequency allocation** — each use case gets a band (e.g. FM radio 87.5–108 MHz).
- **FDM (Frequency Division Multiplexing)** — transmissions separated by **frequency channels**; LoRa splits 868 MHz into channels (867.1, 867.3 … MHz).
- **TDM (Time Division Multiplexing)** — devices transmit **intermittently** to leave the channel free; in LoRa devices are **not synchronized → collisions**.
- **Spread spectrum** — devices transmit **at the same time on the same channel** with a signal structure (**codes** or **symbols**) that lets the receiver recover a signal **buried in noise**.
- **CSS (Chirp Spread Spectrum)** — LoRa's spread spectrum: uses **chirp symbols** instead of codes.

## 5 · Spreading codes — [§1.3 p.13–15][b13]
- **Spreading code** — the per-user code each data bit is multiplied by; **two users cannot share a code**.
- **Orthogonal codes** — codes whose products cancel out; the method **works only if orthogonality holds**.
- **Hadamard matrix (order 4)** — four orthogonal codes: 1 1 1 1 · 1 −1 1 −1 · 1 1 −1 −1 · 1 −1 −1 1.
- **Spreading (transmit)** — transmitted symbols = bit × code.
- **Despreading (receive)** — received symbols × the **same** code, summed and divided by the code length (4) → the bit.
- **Simultaneous transmission** — the antenna receives the **sum** of all users' symbols; each receiver still recovers its own bits.
- **Spreading Factor (SF)** — LoRa's equivalent of a code: **SX1261 has 8 (SF5–SF12)**, **LoRaWAN uses 6 (SF7–SF12)**.

<!-- refs:start -->

[b10]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=10 "Book, PDF p.10"
[b11]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=11 "Book, PDF p.11"
[b12]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=12 "Book, PDF p.12"
[b13]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=13 "Book, PDF p.13"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › 📖 Study guide · sheet 2/8  
⬅️ [IOT Overview](IOT_Overview.md) · ➡️ [IoT, M2M & the IoT end-device](IoT_and_M2M.md)
<!-- nav:end -->
