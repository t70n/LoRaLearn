# Spreading Codes (CDMA): Worked Example

*IOT · Book §1.3 · [p.13–15][b13] · 🎯 Core · 🧮 all numbers re-computed*

> **In one sentence:** With **orthogonal spreading codes**, three users can transmit **at the same time on the same channel**: the antenna receives the **sum** of their signals, and each receiver recovers **its own bits** by multiplying by **its code**, summing and dividing by the code length.

## The codes (Table 2 · [p.13][b13])
Hadamard matrix of order 4:

| User | Spreading code |
|---|---|
| 0 | 1 1 1 1 |
| 1 | 1 −1 1 −1 |
| 2 | 1 1 −1 −1 |
| 3 | 1 −1 −1 1 |

- Property: **orthogonal** (the products of two different codes sum to 0). It **only works if this property is respected**, and **two users cannot have the same code**.

## The method ([p.13–14][b13])
- **Transmit:** each message bit (1) × the spreading code (2) → transmitted symbols (3).
- **Receive:** received symbols (4) × the **same** code (2) → decoded symbols (5); message (6) = **Σ(5) / number of symbols** (here 4).

## Single transmissions (Tables 3–5)
| | bits | code | transmitted |
|---|---|---|---|
| User 1 | 1 0 1 0 | 1 −1 1 −1 | `1 −1 1 −1` · `0 0 0 0` · `1 −1 1 −1` · `0 0 0 0` |
| User 2 | 0 1 0 1 | 1 1 −1 −1 | `0 0 0 0` · `1 1 −1 −1` · `0 0 0 0` · `1 1 −1 −1` |
| User 3 | 1 1 0 0 | 1 −1 −1 1 | `1 −1 −1 1` · `1 −1 −1 1` · `0 0 0 0` · `0 0 0 0` |

(Bit 0 → nothing transmitted: the book uses 0/1 bits, not ±1.)

## Simultaneous transmission (Tables 6–7 · [p.14–15][b14])
The antenna receives the **sum** of the three users, block by block:

| Block | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **Σ received** | `2 −2 0 0` | `2 0 −2 0` | `1 −1 1 −1` | `1 1 −1 −1` |
| User 1 × code → Σ/4 | 4/4 = **1** | 0/4 = **0** | **1** | **0** |
| User 2 × code → Σ/4 | **0** | **1** | **0** | **1** |
| User 3 × code → Σ/4 | **1** | **1** | **0** | **0** |

✅ Each receiver gets back exactly the bits its user sent. Blocks 3 and 4 are the ones the book leaves blank for you.

## From codes to LoRa (§1.3.3 · [p.15][b15])
- LoRa uses a **different** spread-spectrum method (chirps) for the **same purpose**: transmit **at the same time on the same channel**.
- The **SX1261** transceiver offers **8 "spreading codes"** called **Spreading Factors**: **SF5 … SF12** → up to 8 simultaneous transmissions on one channel.
- **LoRaWAN uses only 6: SF7 … SF12.** Details in [Symbols & Spreading Factor](../LoRa_PHY/Symbols_Spreading_Factor.md).

## ⚠️ Traps
- You divide by the **number of symbols per bit** (4), not by the number of users.

## 🚀 Beyond the book
- CDMA codes are exactly orthogonal only when **synchronized**; LoRa's SFs are **quasi-orthogonal** (no synchronization needed), so heavy traffic at one SF still slightly degrades the others.
- **Spreading gain:** each extra SF doubles the symbol length and gains ≈ **2.5 dB** of demodulation SNR (see the [SF–SNR table](../Radio/Transceiver_Datasheet.md)).

## 🔗 Links
- ← [FDM · TDM · Spread spectrum](./Medium_Sharing.md) · → next subject: [RADIO Overview](../Radio/RADIO_Overview.md) · practice: [IOT exercises](./Self_Test/IOT_Exercises.md)

<!-- refs:start -->

[b13]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=13 "Book, PDF p.13"
[b14]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=14 "Book, PDF p.14"
[b15]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=15 "Book, PDF p.15"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › Sharing the medium · sheet 7/8  
⬅️ [FDM · TDM · Spread spectrum](Medium_Sharing.md) · 🗺️ [IOT Overview](IOT_Overview.md) · ➡️ [IOT exercises (book + extra, answers hidden)](Self_Test/IOT_Exercises.md)
<!-- nav:end -->
