# The Throughput Chain: from 6,836 bps to 1.73 bps

*LORA · Book §3.2.1–3.2.6 · [p.25–30][b25] · 🎯 Core · 🧮 verified*

> **In one sentence:** What a user really gets is far below the instantaneous bit rate: **coding rate**, **PHY overhead** (preamble, header, CRC), the **LoRaWAN header** and the **1 % duty cycle** shrink SF7's 6,836 bps to **1.73 bps** of useful data — and SF12's 366 bps to **0.07 bps**.

## The chain (1 byte of user data, BW 125 kHz, CR 4/5)

| Step | What is counted | SF7 | SF12 | Book |
|---|---|---|---|---|
| ① Raw bit rate | $SF\cdot BW/2^{SF}$ | 6,836 bps | 366 bps | [p.25][b25] |
| ② + coding rate | ÷ 1.25 | 5,469 bps | 293 bps | [p.26][b26] |
| ③ + PHY overhead | 8 bits / ToA(1-byte PHY payload) = 8 / 25.85 ms, 8 / 827.39 ms | 309.3 bps | 9.6 bps | [p.28][b28] |
| ④ + LoRaWAN header | 8 bits / ToA(13 + 1 bytes) = 8 / 46.3 ms, 8 / 1,155.1 ms | 172.7 bps | 6.9 bps | [p.30][b30] |
| ⑤ + 1 % duty cycle | ÷ 100 | **1.73 bps** | **0.07 bps** | [p.30][b30] |

- At the user level "**only the amount of useful data transmitted matters**": how many temperature readings per second, minute or hour ([p.29][b29]).
- The LoRaWAN header is **usually 13 bytes** ([p.29][b29]); a 1-byte reading therefore travels in a **14-byte** PHY payload (gateway log shows "payload size: 14 bytes", Figure 21).

## What it means in practice
- SF7: one 14-byte frame every **4.6 s** at most (46.3 ms on, 99 × 46.3 ms off).
- SF12: one frame every **≈ 115 s** at most.
- Fair-use policies can be stricter: TTN allows **30 s of uplink airtime per day** → ≈ **647** frames/day at SF7 but only **25** at SF12 ([Duty cycle & fair use](./Duty_Cycle_Fair_Use.md)).

## ⚠️ Traps
- Sending **more bytes per frame** amortizes the fixed overhead: batching readings improves throughput.
- A high SF costs **airtime twice**: slower symbols **and** longer silence afterwards.

## 🚀 Beyond the book
- This is why ADR pushes devices to the **lowest SF** their link allows ([ADR](../LoRaWAN_MAC/Data_Rates_ADR.md)) and why payload codecs pack data into **bits**, not JSON text.
- The duty cycle limits the **device**; the gateway has its **own** duty cycle on downlinks, making downlinks even scarcer ([Confirmed frames](../LoRaWAN_MAC/Confirmed_Frames.md)).

## 🔗 Links
- ← [Time on Air](./Time_on_Air.md) · → [Duty cycle & fair use](./Duty_Cycle_Fair_Use.md)

<!-- refs:start -->

[b25]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"
[b26]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=26 "Book, PDF p.26"
[b28]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=28 "Book, PDF p.28"
[b29]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=29 "Book, PDF p.29"
[b30]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **3 · LoRa modulation — PHY (Ch. 3)** › Speed · sheet 8/12  
⬅️ [Time on Air](Time_on_Air.md) · 🗺️ [LORA Overview](LORA_Overview.md) · ➡️ [Duty cycle & fair-use policies](Duty_Cycle_Fair_Use.md)
<!-- nav:end -->
