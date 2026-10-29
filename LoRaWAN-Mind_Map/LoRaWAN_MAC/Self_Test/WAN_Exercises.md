# WAN — Exercises (answers hidden: click ▸ to reveal)

*Scenario exercises built on the book's captures and tables (Ch. 4, §4.1–4.3, §4.6–4.8). Book exercises on security/activation are in [SEC exercises](../../Security_Activation/Self_Test/SEC_Exercises.md).*

---

**E1 — Timeline of a class A uplink.** A class A device ends an uplink on 868.3 MHz at SF10 at t = 0. When and with which parameters are RX1 and RX2 opened (EU868 defaults)? What happens if a downlink for it arrives in RX1?
<details><summary>Answer</summary>

**RX1 at t = 1 s** (± 20 µs) on **868.3 MHz, SF10, 125 kHz** (same as the uplink) · **RX2 at t = 2 s** on the **fixed** RX2 settings (869.525 MHz; DR depends on the network). If a frame for the device arrives in RX1, **RX2 is not opened**. → [Classes](../Device_Classes.md)
</details>

**E2 — Reaching a sensor.** A user wants to send a command to a class A sensor that uplinks once an hour. When can it arrive? Which flag helps when several commands are queued?
<details><summary>Answer</summary>

Only in **RX1/RX2 right after the next uplink** — up to an hour later. With several commands queued, the server sends **one per uplink** and sets **FPending = 1**; the device may choose to send extra uplinks to fetch them faster. → [Confirmed frames](../Confirmed_Frames.md)
</details>

**E3 — Choose a class.** (a) A battery-powered parking sensor; (b) a mains-powered street-light controller that must react within seconds; (c) a battery-powered valve that must accept a command every 2 minutes. Which class?
<details><summary>Answer</summary>

(a) **Class A** (lowest power; downlinks rare) · (b) **Class C** (always listening; mains power) · (c) **Class B** (scheduled slots synchronized by beacons: reachable regularly without transmitting, less power than C). → [Classes](../Device_Classes.md)
</details>

**E4 — Read the logs.** Sequence: `FCnt=2 ConfirmedDataUp` · `NFCnt=1 ConfirmedDataDown, ACK=1` · `FCnt=3 ConfirmedDataUp, ACK=1` · `NFCnt=2 ConfirmedDataDown, ACK=1, no data`. Explain each ACK.
<details><summary>Answer</summary>

NFCnt=1's ACK confirms **FCnt=2**; FCnt=3's ACK confirms **NFCnt=1**; NFCnt=2 (empty) exists only to confirm **FCnt=3**. Four frames for two data exchanges: that is why confirmed traffic should be **rare**. → [Confirmed frames](../Confirmed_Frames.md)
</details>

**E5 — Decode a LinkADRReq.** A downlink carries `DataRate_TXPower = 0x51`, `ChMask = 0x00FF`, `ChMaskCntl = 0`, `NbTrans = 1`. What does the NS ask?
<details><summary>Answer</summary>

High nibble **5 → DR5 = SF7/125 kHz**; low nibble **TXPower index 1**; channels **0–7 enabled**; send each uplink **once**. The device answers **LinkADRAns Status 0x07** (channel mask, data rate and power all accepted). *(Beyond the book: TXPower 1 = MaxEIRP − 2 dB = 14 dBm EIRP in EU868.)* → [ADR](../Data_Rates_ADR.md)
</details>

**E6 — Silent network.** An ADR-enabled device sends 70 unconfirmed uplinks without any downlink. What does the protocol make it do, and why?
<details><summary>Answer</summary>

It sets **ADRAckReq** to force the NS to answer (LinkADRReq can only ride on a downlink). If still nothing comes, it assumes the link is lost and **raises PT / SF** step by step until it reconnects. *(Defaults: ADRAckReq after 64 uplinks, then one step every 32.)* → [ADR](../Data_Rates_ADR.md)
</details>

**E7 — Channels for ABP.** An ABP device and an OTAA device join the same TTN network in EU868. How many uplink channels does each use by default, and why?
<details><summary>Answer</summary>

**ABP: 3** (868.1, 868.3, 868.5 MHz) — it never receives a Join-Accept. **OTAA: 8** — 3 mandatory + **5 from the CFList** (867.1–867.9 MHz). ABP can get more only from the firmware or via **NewChannelReq**. → [Channels](../Channels_Frequency_Plans.md)
</details>

**E8 — Which gateway?** A device's last uplink was heard by gateway G1 (RSSI −118 dBm) and G2 (RSSI −96 dBm). Which gateway sends the next downlink? And for a device that never transmitted?
<details><summary>Answer</summary>

**G2** (best RSSI among gateways that heard the **last** uplink). A device that **never transmitted** cannot be reached at all, whatever its class. → [Classes](../Device_Classes.md)
</details>

**E9 — Payload limit.** At DR0 you want to send a 60-byte application payload. Possible? What are the options?
<details><summary>Answer</summary>

No: max **51 bytes** at DR0–DR2 (EU868). Options: move to **DR3 (115 B)** or **DR4+ (242 B)** if the link allows, **split** the data over two frames, or **compress/pack** it. → [MAC layer](../../Frame/MAC_Layer_Fields.md)
</details>

**E10 — ⭐ RX2 settings.** Your OTAA device on TTN receives downlinks in RX2 at SF9 but your ABP device configured with "RX2 = SF12" never does. Explain.
<details><summary>Answer</summary>

TTN uses **RX2 = 869.525 MHz at DR3 (SF9)**, announced to OTAA devices in **DLSettings**. The ABP device kept the **Regional Parameters default DR0 (SF12)** → it listens at the wrong SF. Fix: configure RX2 = DR3 in the ABP firmware, or let the NS send **RXParamSetupReq**. → [Channels](../Channels_Frequency_Plans.md) · [ABP vs OTAA](../../Security_Activation/ABP_vs_OTAA.md)
</details>

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Practice · sheet 13/13  
⬅️ [Power, SF & range trade-off](../Power_Range_Tradeoff.md) · 🗺️ [WAN Overview](../WAN_Overview.md) · ➡️ [SEC Overview](../../Security_Activation/SEC_Overview.md)
<!-- nav:end -->
