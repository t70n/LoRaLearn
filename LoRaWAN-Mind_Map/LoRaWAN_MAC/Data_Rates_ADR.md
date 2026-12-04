# Data Rate (DR) & Adaptive Data Rate (ADR)

*WAN · Book §4.8.1–4.8.2 · [p.65–69][b65] · 🎯 Core*

> **In one sentence:** A **Data Rate** names an (SF, BW) pair — DR0 = SF12 … DR5 = SF7, DR6 = SF7/250 kHz in EU868 — and with **ADR** the **Network Server** watches RSSI, SNR and losses over several uplinks and tells the device, with a **piggybacked LinkADRReq**, which DR and power to use.

## Data rates in EU868 (Table 16 · [p.65][b65])

| DR | SF | BW |
|---|---|---|
| DR0 | SF12 | 125 kHz |
| DR1 | SF11 | 125 kHz |
| DR2 | SF10 | 125 kHz |
| DR3 | SF9 | 125 kHz |
| DR4 | SF8 | 125 kHz |
| DR5 | SF7 | 125 kHz |
| DR6 | SF7 | 250 kHz |

Bit rate: $SF\cdot BW/2^{SF}$ → see [Symbol time & bit rate](../LoRa_PHY/Symbol_Time_Bit_Rate.md).

## ADR — why and how ([p.65–66][b65])
Choosing SF and PT by hand is hard, and the best setting changes with the **environment** and the **weather** → let the **NS** compute the best SF / PT. It checks:
- **RSSI** at the gateway vs **sensitivity + margin**;
- **SNR** vs **minimum SNR + margin**;
- **packet loss**, estimated from gaps in the **frame counter**.
It **averages** RSSI and SNR over **several uplinks**. **The ADR algorithm is not defined by the specification**: each NS has its own.

**Example algorithm (Figure 75 · [p.66][b66])**
```
 new frame → SNR > SNRmin + margin ?  and/or  RSSI > sensitivity + margin ?
   NO  → increase PT (up to max) and/or increase SF (up to SF12)
   YES → decrease SF (down to SF7) and/or decrease PT (down to min)
```

## The MAC exchange ([p.66–68][b66])
- The device must set the **ADR flag** in its uplinks.
- NS → **LinkADRReq**; device → **LinkADRAns** (accepted or discarded).
- **LinkADRReq is piggybacked** in a downlink data message (piggybacking = using a data transfer to carry a command, an ACK or management info).

**Captured scenario (Figures 77–81):**

| Frame | Content |
|---|---|
| FCnt = 5 (uplink) | confirmed, **SF9**, **ADR = 1** |
| NFCnt = 7 (downlink) | ACK + **LinkADRReq**: DataRate_TXPower = 0x51 → **DataRate 5 (SF7)**, **TXPower 1**; ChMask 0x00FF; ChMaskCntl 0; **NbTrans 1** |
| FCnt = 6 (uplink) | **LinkADRAns**, Status 0x07 = ChannelMaskAck 1 · DataRateAck 1 · PowerAck 1 → now **SF7** |

## When no downlink comes: ADRAckReq ([p.68–69][b68])
- No downlink → no LinkADRReq → no optimization. So, when the device **hasn't heard the NS for a long time**, it sets the **ADRAckReq** bit to **explicitly ask** for an answer (Figure 82).
- Capture (Figure 83): uplink FCnt = 77 with ADRAckReq → the NS answers (NFCnt = 2); no change needed (already SF7 and best PT).
- **No answer within a given time** → the device considers the link **lost** and **increases SF / PT** step by step until it reconnects.
- **NbTrans**: ADR can also make the device send **each unconfirmed uplink NbTrans times** (field of LinkADRReq).

## ⚠️ Traps
- **DR goes up when SF goes down.**
- The **device** enables ADR (flag); the **network** decides (algorithm).
- LinkADRReq **needs a downlink** to ride on; that is what ADRAckReq is for.

## 🚀 Beyond the book
- **TXPower** is an index: 0 = MaxEIRP (16 dBm in EU868), each step −2 dB (TXPower 1 = 14 dBm EIRP). **ChMask 0x00FF** = channels 0–7 enabled.
- Device back-off (EU868 defaults): ADR_ACK_CNT ≥ **ADR_ACK_LIMIT = 64** → set ADRAckReq; after **ADR_ACK_DELAY = 32** more uplinks without downlink → first raise power to max, then lower the DR one step every 32 uplinks, finally re-enable default channels.
- Common NS algorithm (Semtech's reference, used by TTN/ChirpStack): take the **max SNR of the last ~20 uplinks**, subtract the SNR required at the current DR and an **installation margin (≈ 10 dB)**; each **3 dB** of surplus → one DR step up; once at the fastest DR, the remaining steps lower the TX power instead.
- Disable ADR (or use network-side "blind" ADR) for **mobile** devices: their link changes faster than the averaging window.

## 🔗 Links
- ← [MAC commands](./MAC_Commands.md) · → [Channels & frequency plans](./Channels_Frequency_Plans.md) · [Power, SF & range](./Power_Range_Tradeoff.md)

<!-- refs:start -->

[b65]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=65 "Book, PDF p.65"
[b66]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=66 "Book, PDF p.66"
[b68]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=68 "Book, PDF p.68"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Network management · sheet 10/13  
⬅️ [MAC commands](MAC_Commands.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [Channels & frequency plans (EU868)](Channels_Frequency_Plans.md)
<!-- nav:end -->
