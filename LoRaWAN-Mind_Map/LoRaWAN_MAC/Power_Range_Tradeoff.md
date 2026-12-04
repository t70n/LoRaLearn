# Power, SF & Range Trade-off

*WAN · Book §4.8.4 · [p.71][b71] · 🎯 Core*

> **In one sentence:** A device saves energy by **lowering its transmit power** or its **SF** (each SF step down **halves the Time on Air**), but both **shrink the range** — the gateway's sensitivity falls from **−137 dBm (SF12)** to **−123 dBm (SF7)** — so PT and SF must be tuned **together**, from measured RSSI/SNR margins or by **ADR**.

## Two parameters drive consumption ([p.71][b71])

| Parameter | Why it costs energy |
|---|---|
| **Time on Air** | the longer the message, the longer the radio is powered |
| **Transmit power PT** | more power out = more current drawn |

## Lever 1 — reduce PT
- Saves energy, but the device **may no longer reach** the gateway.
- Only possible if the **margin** between the power received by the gateway and its sensitivity is **large enough**.

## Lever 2 — reduce SF
- **SF − 1 ⇒ Time on Air ÷ 2** ([Symbol time](../LoRa_PHY/Symbol_Time_Bit_Rate.md)).
- But it **drastically reduces** the gateway's sensitivity and its ability to pull the signal out of the noise:

| Transmitter SF | Receiver sensitivity | Minimum SNR (Table 21) |
|---|---|---|
| 7 | −123 dBm | −7.5 dB |
| 8 | −126 dBm | −10 dB |
| 9 | −129 dBm | −12.5 dB |
| 10 | −132 dBm | −15 dB |
| 11 | −134.5 dBm | −17.5 dB |
| 12 | −137 dBm | −20 dB |

(Sensitivities from the LoRa modem calculator, SNRs from the SX1261 datasheet.)

## The rule ([p.71][b71])
Reducing SF **and** PT both shorten the range → adjust them **consistently**. In practice: check **SNR and RSSI on the gateway** (empirical method) — **or use ADR**.

## ⚠️ Traps
- From SF12 to SF7 you save ≈ **25×** airtime (1,155 → 46 ms for 14 bytes) but lose **14 dB** of sensitivity (≈ 5× less range in free space).
- Lower SF also **frees the channel** for others — a network-wide benefit, not only a battery one.

## 🚀 Beyond the book
- Rule of thumb: each SF step ≈ **+2.5 dB** of budget ≈ **+33 % range** in free space ($10^{2.5/20}$).
- ADR does exactly this trade-off automatically, keeping an **installation margin** (≈ 10 dB) → [ADR](./Data_Rates_ADR.md).

## 🔗 Links
- ← [Channels & frequency plans](./Channels_Frequency_Plans.md) · → next subject: [SEC Overview](../Security_Activation/SEC_Overview.md) · related: [Energy consumption](../LoRa_PHY/Energy_Consumption.md) · [SF–SNR table](../Radio/Transceiver_Datasheet.md)

<!-- refs:start -->

[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Network management · sheet 12/13  
⬅️ [Channels & frequency plans (EU868)](Channels_Frequency_Plans.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [WAN exercises](Self_Test/WAN_Exercises.md)
<!-- nav:end -->
