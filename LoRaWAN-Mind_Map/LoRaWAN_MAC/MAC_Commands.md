# MAC Commands

*WAN · Book §4.7 · [p.63–64][b63] · 🎯 Core*

> **In one sentence:** MAC commands are the **network-administration messages** exchanged between the **Network Server** and the **device's LoRaWAN stack** — each identified by a **CID** — and they must **never reach** the Application Server or the device's user application.

## Who sees them ([p.63–64][b63])
- They belong to the **LoRaWAN stack** on both sides.
- The **Application Server should never receive** them; the **device's user application should not be aware** of them.

## The 1.0.4 command set (Table 15 · [p.64][b64])

| CID | Command | Sent by | Purpose |
|---|---|---|---|
| 0x02 | **LinkCheckReq** | device | validate its **connectivity** to the network |
| 0x02 | **LinkCheckAns** | NS | answer: received **signal margin** (link quality) |
| 0x03 | **LinkADRReq** | NS | change **data rate, TX power, redundancy (NbTrans), channel mask** |
| 0x03 | **LinkADRAns** | device | acknowledge LinkADRReq |
| 0x04 | **DutyCycleReq** | NS | set the **maximum aggregated duty cycle** |
| 0x04 | DutyCycleAns | device | acknowledge |
| 0x05 | **RXParamSetupReq** | NS | set the **reception slot parameters** |
| 0x05 | RXParamSetupAns | device | acknowledge |
| 0x06 | **DevStatusReq** | NS | request the device **status** |
| 0x06 | **DevStatusAns** | device | **battery level** and **radio status** |
| 0x07 | **NewChannelReq** | NS | create or modify a **radio channel** |
| 0x07 | NewChannelAns | device | acknowledge |
| 0x08 | **RXTimingSetupReq** | NS | set the **timing** of the reception slots |
| 0x08 | RXTimingSetupAns | device | acknowledge |
| 0x09 | **TXParamSetupReq** | NS | set max **dwell time** and **MaxEIRP** (local regulations) |
| 0x09 | TXParamSetupAns | device | acknowledge |
| 0x0A | **DlChannelReq** | NS | shift the **RX1 downlink frequency** away from the uplink one (asymmetric channel) |
| 0x0A | DlChannelAns | device | acknowledge |
| 0x0D | **DeviceTimeReq** | device | ask for the current **GPS time** |
| 0x0D | DeviceTimeAns | NS | answer |

**Req/Ans pairs share the CID**; the direction tells them apart.

## Transport
- Usually **piggybacked** in a data frame (e.g. LinkADRReq inside a downlink — [ADR](./Data_Rates_ADR.md)); they travel in the **FOpts** field of the frame header ([MAC layer](../Frame/MAC_Layer_Fields.md)).
- ABP devices rely on MAC commands for settings OTAA gets in the Join-Accept (RX delay, DLSettings, channels) → [ABP vs OTAA](../Security_Activation/ABP_vs_OTAA.md).

## ⚠️ Traps
- **LinkCheck** is initiated by the **device**; **DevStatus** by the **network**.
- **DeviceTimeReq** is a **device** request (for clock sync, class B).
- A command visible in your application payload means a broken stack — MAC commands are **not** application data.

## 🚀 Beyond the book
- Two transports: in **FOpts** (≤ 15 bytes, piggybacked; clear text in 1.0.x) or as the whole **FRMPayload with FPort = 0** (encrypted with the NwkSKey).
- **LinkCheckAns** = Margin (dB above the demodulation floor) + **GwCnt** (how many gateways heard the request). **DevStatusAns** battery: 0 = external power, 1–254 = level, 255 = unknown; margin = SNR of the last DevStatusReq.
- **Class B** adds PingSlotInfo (0x10), PingSlotChannel (0x11), BeaconFreq (0x13). **LoRaWAN 1.1** adds ResetInd (0x01), RekeyInd (0x0B), ADRParamSetup (0x0C), ForceRejoin (0x0E), RejoinParamSetup (0x0F).

## 🔗 Links
- ← [Confirmed frames](./Confirmed_Frames.md) · → [Data Rate & ADR](./Data_Rates_ADR.md)

<!-- refs:start -->

[b63]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=63 "Book, PDF p.63"
[b64]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=64 "Book, PDF p.64"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Network management · sheet 9/13  
⬅️ [Confirmed & unconfirmed frames](Confirmed_Frames.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [Data Rate & Adaptive Data Rate (ADR)](Data_Rates_ADR.md)
<!-- nav:end -->
