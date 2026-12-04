# Time on Air (ToA)

*LORA · Book §3.1.3, §3.2.4–3.2.5, §3.3.1 · [p.24–32][b24] · 🎯 Core · 🧮 verified*

> **In one sentence:** The Time on Air is the duration of the **whole LoRa frame** — preamble, header, payload, CRC — i.e. the **number of symbols × $T_{symbol}$**; a 14-byte LoRaWAN frame (13-byte header + 1 byte of data) lasts **46.3 ms at SF7** and **1,155 ms at SF12**.

## What the frame contains (Figure 15/17 · [p.25–28][b25])
```
| Preamble + Header | PHY payload (P bytes) = LoRa data | CRC |
|<------------------------ LoRa frame = Time on Air ------------>|
```
- **Preamble** — lets the receiver **synchronize**.
- **Header** — optional, after the preamble.
- **CRC** — frame integrity check at the end.
- **PHY payload** — the LoRa data; in LoRaWAN it contains the **LoRaWAN header (≈ 13 bytes) + user data** (Figure 19, [p.29][b29]).

## The formula ([p.31][b31])

$$ToA = n_{symbol}\cdot T_{symbol},\qquad T_{symbol}=\frac{2^{SF}}{BW}$$

$$n_{symbol}=(n_{preamble}+4.25)+8+\max\left(\left\lceil\frac{8\cdot Payload-4\cdot SF+28+16-20\cdot H}{4\,(SF-2\cdot DE)}\right\rceil\cdot(CR+4),\ 0\right)$$

- **Payload** = PHY payload in bytes · **SF** · **H = 0** with the header **enabled**, 1 otherwise · **DE = 1** with **low-data-rate optimization**, 0 otherwise · **CR = 1…4** (4/5…4/8) · the **+16** is the payload CRC.

🧮 **Worked check of 46.3 ms ([p.31–32][b31]):** n_preamble = 8, Payload = 14, SF = 7, H = 0, DE = 0, CR = 1

$$n_{symbol}=(8+4.25)+8+\left\lceil\frac{112-28+28+16}{28}\right\rceil\cdot5 = 12.25+8+5\cdot5=45.25$$

$$ToA = 45.25\times1.024\text{ ms} = \mathbf{46.3\ ms}$$

## Reference values (BW 125 kHz, CR 4/5, preamble 8)

| PHY payload | SF7 | SF12 | Source |
|---|---|---|---|
| 1 byte | **25.85 ms** | **827.39 ms** | modem calculator ([p.28][b28]) |
| 14 bytes (13 + 1) | **46.3 ms** | **1,155.1 ms** | gateway logs, Figure 21 ([p.30][b30]) |

ToA of the 14-byte LoRaWAN frame for every SF: SF7 46.3 · SF8 82.4 · SF9 164.9 · SF10 288.8 · SF11 659.5 · SF12 1,155.1 ms.

## ⚠️ Traps
- The preamble alone is **12.25 symbols** (8 + 4.25): at SF12 that is already **401 ms**.
- **SF − 1 roughly halves ToA** ([§4.8.4 p.71][b71]) — not exactly, because the payload symbol count also changes.
- The +8 is a **fixed** 8 symbols (header and first payload bits) — it is there even with H = 1.

## 🚀 Beyond the book
- **DE = 1 is mandatory** when $T_{symbol}$ > 16 ms (SF11 and SF12 at 125 kHz): the formula's denominator becomes $4(SF-2)$. The 1,155.1 ms value already uses DE = 1.
- The gateway's JSON reports `air_time` in **nanoseconds**: `46336000` = 46.336 ms ([p.89][b89]).
- Airtime calculators: Semtech's, TTN's "LoRaWAN airtime calculator", or `lora-packet`-style libraries.

## 🔗 Links
- ← [Coding Rate](./Coding_Rate.md) · → [Throughput chain](./Throughput_Chain.md) · [Duty cycle](./Duty_Cycle_Fair_Use.md) · [PHY layer](../Frame/PHY_Layer.md)

<!-- refs:start -->

[b24]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=24 "Book, PDF p.24"
[b25]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"
[b28]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=28 "Book, PDF p.28"
[b29]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=29 "Book, PDF p.29"
[b30]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"
[b31]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=31 "Book, PDF p.31"
[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"
[b89]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=89 "Book, PDF p.89"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Speed · sheet 7/12  
⬅️ [Coding Rate (error correction)](Coding_Rate.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [The throughput chain: 6,836 bps → 1.73 bps](Throughput_Chain.md)
<!-- nav:end -->
