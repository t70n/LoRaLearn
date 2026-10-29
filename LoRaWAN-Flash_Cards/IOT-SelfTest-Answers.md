# Subject 1 — Self-Test Answers: IoT, LPWAN & Medium Sharing

*Questions: [IOT-SelfTest-Questions.md](IOT-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful. Every tag links to the book page it comes from.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. The IoT Device
📖 Review: [IOT Overview](../LoRaWAN-Mind_Map/IoT_LPWAN/IOT_Overview.md) · [IoT, M2M & the IoT end-device](../LoRaWAN-Mind_Map/IoT_LPWAN/IoT_and_M2M.md)

### IOT-ST-01
**M2M (Machine-to-Machine)** is the set of wired or wireless technologies that let systems **exchange information automatically, without human intervention**. The **IoT** is a **wider vision of M2M**: devices come not only from industry but also from **common public use** [p.10][b10].

### IOT-ST-02
**Low power consumption, low computing power, small size, low price** [p.10][b10]. The fifth feature is the ability to **communicate data over a wireless network** [p.11][b11].

### IOT-ST-03
**Hardware devices**, **connectivity coverage**, and **cloud services** (data storage, visualization platforms) [p.10][b10].

---

## 2. Wireless Protocols and LPWAN
📖 Review: [Range × bandwidth × power: LPWAN](../LoRaWAN-Mind_Map/IoT_LPWAN/Wireless_Protocols_LPWAN.md)

### IOT-ST-04
**Bandwidth** (vertical) versus **range** (horizontal). The chart **does not show power consumption**, which is decisive for IoT devices [p.11][b11].
**Trap:** the top-right corner (more range and bandwidth) is not "best" for a battery-powered sensor.

### IOT-ST-05
NFC is a **very low-power** protocol: it even runs **without any energy storage** [p.11][b11]. Its bad position only reflects range and bandwidth.

### IOT-ST-06
**Low Power Wide Area Network**: low bandwidth, long range, very low power. Members: **NB-IoT, LTE-M, Sigfox, LoRaWAN** [p.11][b11].

### IOT-ST-07
**Sigfox and LoRaWAN** [p.11][b11]. NB-IoT and LTE-M are also LPWANs but **cellular**. ⭐ They run in operators' **licensed** spectrum with a SIM/subscription, whereas LoRaWAN uses **licence-free** ISM bands where anyone can deploy a gateway.

### IOT-ST-25
Meter: **low bandwidth, long range, very low power** → an **LPWAN** (LoRaWAN, Sigfox, NB-IoT). Camera: **high bandwidth**, mains-powered → **Wi-Fi or 4G/5G** [p.11][b11]. The chart alone would hide the meter's decisive criterion: **power**.

---

## 3. Frequency Bands
📖 Review: [Free (ISM) frequency bands](../LoRaWAN-Mind_Map/IoT_LPWAN/ISM_Frequency_Bands.md)

### IOT-ST-08
There is **no need to ask for authorization**, and they are **free of charge** [p.11][b11].

### IOT-ST-09
**13.56 MHz** RFID/NFC · **433 MHz** walkie-talkie, remote control, LoRa · **868 MHz** Sigfox, LoRa · **2.4 GHz** Wi-Fi, Bluetooth, Zigbee, LoRa · **5 GHz** Wi-Fi [p.12][b12].

### IOT-ST-10
LoRa can use **433 MHz, 868 MHz or 2.4 GHz**; **LoRaWAN uses only 868 MHz** in Europe [p.12][b12].
**Trap:** don't confuse the modulation (LoRa) with the network protocol (LoRaWAN).

### IOT-ST-11
**No.** Power is capped (**14 dBm = 25 mW** in the 868 MHz band for LoRaWAN devices) [p.18][b18], and a **1 % duty cycle** applies per sub-band [p.30][b30]. "Free" means licence-free and fee-free, not rule-free.

---

## 4. Sharing the Medium
📖 Review: [FDM · TDM · Spread spectrum](../LoRaWAN-Mind_Map/IoT_LPWAN/Medium_Sharing.md)

### IOT-ST-12
The medium is **the air**, used by **all** wireless transmitters, so devices must not interfere with each other. First level: **frequency bands are allocated to each use case**, e.g. FM radio **87.5–108 MHz** in Europe [p.12][b12].

### IOT-ST-13
- **FDM**: transmissions separated by **frequency channels**.
- **TDM**: devices transmit **intermittently** to leave the channel free.
- **Spread spectrum**: devices transmit **at the same time on the same channel**, with a signal structure (codes or symbols) that lets the receiver retrieve a signal buried in the noise.

[p.12][b12]

### IOT-ST-14
**All three** [p.12–13][b12]: **FDM** — the 868 MHz band is split into channels (867.1, 867.3 … MHz); **TDM** — no continuous transmission; **spread spectrum** — **Chirp Spread Spectrum**, several devices on one channel.

### IOT-ST-15
LoRa devices are **not synchronized**: nothing schedules who talks when, so two frames can overlap [p.12][b12].

### IOT-ST-16
Even if **many devices use the same channel**, they can **all transmit at the same time** [p.13][b13].

### IOT-ST-17
Most use **codes**; LoRa uses **symbols called chirps**, hence **Chirp Spread Spectrum (CSS)** [p.13][b13].

---

## 5. Spreading Codes
📖 Review: [Spreading codes (CDMA) worked example](../LoRaWAN-Mind_Map/IoT_LPWAN/Spreading_Codes_CDMA.md) · [IOT exercises](../LoRaWAN-Mind_Map/IoT_LPWAN/Self_Test/IOT_Exercises.md)

### IOT-ST-18
The **Hadamard matrix of order 4**: `1 1 1 1 · 1 −1 1 −1 · 1 1 −1 −1 · 1 −1 −1 1`. The codes must be **orthogonal**, and **two users cannot share a code** [p.13][b13].

### IOT-ST-19
**Transmit:** each bit is **multiplied by the user's spreading code** and the result is sent. **Receive:** the received symbols are multiplied by the **same code**, then **summed and divided by the number of symbols** (4) to recover the bit [p.13–14][b13].

### IOT-ST-20
Sum = `1 −1 1 −1` + `0 0 0 0` + `1 −1 −1 1` = **`2 −2 0 0`**. User 3: `2 −2 0 0` × `1 −1 −1 1` = `2 2 0 0` → 4 / 4 = **1** ✓ [p.14–15][b14].

### IOT-ST-21
Sum = `0 0 0 0` + `1 1 −1 −1` + `1 −1 −1 1` = **`2 0 −2 0`**. User 1: × `1 −1 1 −1` = `2 0 −2 0` → 0 / 4 = **0** ✓ [p.15][b15].

### IOT-ST-26
Block 3: Σ = **`1 −1 1 −1`** (only user 1) → user 1 decodes **1**, users 2 and 3 decode **0**. Block 4: Σ = **`1 1 −1 −1`** (only user 2) → user 2 decodes **1**, users 1 and 3 decode **0**. Full messages: **1 0 1 0 · 0 1 0 1 · 1 1 0 0** ✓ [p.14–15][b14].

### IOT-ST-22
The SX1261 has **8** (SF5 to SF12); **LoRaWAN uses 6** (SF7 to SF12) [p.15][b15].

### IOT-ST-23
⭐ Spreading Factors are only **quasi-orthogonal**: a strong signal at one SF still raises the interference seen by a weak signal at another SF (**inter-SF interference**), and two frames at the **same SF** and channel collide (the stronger may survive by capture). Real capacity is lower than "one transmission per SF".

### IOT-ST-24
⭐ In pure ALOHA, throughput peaks at ≈ **18 %** of channel time and **collisions grow with load and airtime**. Shorter frames — **lower SF**, as chosen by ADR — reduce both the collision probability and the channel occupancy, so capacity is managed through **airtime**.

---

## 6. Multiple Choice
📖 Review: [IOT Overview](../LoRaWAN-Mind_Map/IoT_LPWAN/IOT_Overview.md)

### IOT-MC-01
**Key:** A T · B F · C T · D T
- **A, D — True.** IoT embedded systems have **low computing power** and a **low price** [p.10][b10].
- **B — False.** They have **low power consumption** and low-bandwidth needs.
- **C — True.** The second feature is the ability to **communicate over a wireless network** [p.11][b11].

### IOT-MC-02
**Key:** A T · B F · C F · D T
- **A — True.** FDM: the 868 MHz band is split into channels [p.12][b12].
- **B — False.** Devices are **not synchronized**, so collisions can occur [p.12][b12].
- **C — False.** LoRa **doesn't allow** continuous transmission (TDM) [p.12][b12].
- **D — True.** Spread spectrum lets many devices share one channel simultaneously [p.13][b13].

### IOT-MC-03
**Key:** A T · B F · C T · D T
- **A, D — True.** Table 1 [p.12][b12].
- **B — False.** LoRa can use 433 MHz, but **LoRaWAN uses only 868 MHz** in Europe [p.12][b12].
- **C — True.** No authorization and free of charge [p.11][b11].

<!-- refs:start -->

[b10]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=10 "Book, PDF p.10"
[b11]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=11 "Book, PDF p.11"
[b12]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=12 "Book, PDF p.12"
[b13]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=13 "Book, PDF p.13"
[b14]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=14 "Book, PDF p.14"
[b15]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=15 "Book, PDF p.15"
[b18]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"
[b30]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"

<!-- refs:end -->
