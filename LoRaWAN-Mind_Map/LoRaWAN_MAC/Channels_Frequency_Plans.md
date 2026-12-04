# Channels & Frequency Plans (EU868)

*WAN · Book §4.8.3, §4.5.6, §5.2.1 · [p.70–71][b70] · [p.58][b58] · [p.77][b77] · 🎯 Core*

> **In one sentence:** In EU868 (863–870 MHz) every device knows **three mandatory channels — 868.1, 868.3, 868.5 MHz** — and receives up to **five more** (867.1–867.9 MHz) in the **Join-Accept CFList**; downlinks use RX1 (uplink channel) or the **RX2 channel 869.525 MHz**; operators share **867.1/867.3/867.9 MHz** for roaming, and gateways must use the same plan as their NS.

## Mandatory channels (Table 17 · [p.70][b70])

| Channel | Data rate | Direction |
|---|---|---|
| 868.1 MHz | DR0 – DR5 | uplink / downlink |
| 868.3 MHz | DR0 – DR5 | uplink / downlink |
| 868.5 MHz | DR0 – DR5 | uplink / downlink |

## Plans added by the network ([p.70][b70])

| Channel | Regional Parameters default | TTN | Direction |
|---|---|---|---|
| 867.1 · 867.3 · 867.5 · 867.7 · 867.9 MHz | DR0 – DR5 | DR0 – DR5 | uplink / downlink |
| **869.525 MHz** | **DR0** (SF12) | **DR3** (SF9) | **downlink (RX2)** |

The RX2 data rate is a network choice, sent to OTAA devices in **DLSettings**: check your network's documentation.

**Roaming plan (Table 20)** — the LoRa Alliance recommends sharing **867.1, 867.3, 867.9 MHz** (DR0–DR5) so that **another operator's gateways** can receive a roaming device.

## How a device learns its channels
- **OTAA**: the **CFList** of the Join-Accept carries **channels 3 to 7** (5 frequencies × 3 bytes + 1-byte CFListType) → **8 channels max** with the 3 mandatory ones ([p.58][b58]).
- **ABP**: no Join-Accept → the device sticks to the **3 mandatory channels**, unless the user **stores** the others in the firmware ([p.70][b70]) (or the NS adds them with **NewChannelReq**).
- **Gateway**: must be configured with the **NS's frequency plan** ([p.71][b71]); a TTN v3 gateway listens to (Figure 88, [p.77][b77]):
```
 867.1 867.3 867.5 867.7 867.9 868.1 868.3 868.5 MHz  SF7–SF12, BW125  (LORA_MULTI_SF)
 868.3 MHz                                          SF7,  BW250       (LORA_STANDARD = DR6)
```

## ⚠️ Traps
- **Mandatory = 868.1/.3/.5**, not 867.x.
- **RX1** uses the **uplink's** channel; **RX2** uses the **fixed** 869.525 MHz.
- An ABP device without extra channels uses only 3 channels → more collisions.
- **RX2 data rate** differs between networks: DR0 (SF12) by default, DR3 (SF9) on TTN — a device listening at the wrong SF misses every RX2 downlink.

## 🚀 Beyond the book
- 869.525 MHz sits in the **869.4–869.65 MHz** sub-band (**10 % duty cycle, 500 mW ERP**) → ideal for gateway downlinks and class B beacons.
- EU868 also defines **DR7 = FSK 50 kbps** (868.8 MHz on TTN) and, in recent Regional Parameters, **LR-FHSS** data rates **DR8–DR11**.
- **RX1DROffset** (in DLSettings / RXParamSetupReq) lets RX1 use a faster DR than the uplink.
- A modern gateway concentrator (SX1302/SX1303) demodulates **8 multi-SF channels + 1 single-SF channel + 1 FSK channel** at once.

## 🔗 Links
- ← [Data Rate & ADR](./Data_Rates_ADR.md) · → [Power, SF & range](./Power_Range_Tradeoff.md) · [OTAA: CFList](../Security_Activation/OTAA_Join.md) · [Gateway configuration](../Networks_Servers/Configuration_Steps.md)

<!-- refs:start -->

[b58]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=58 "Book, PDF p.58"
[b70]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=70 "Book, PDF p.70"
[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"
[b77]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=77 "Book, PDF p.77"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Network management · sheet 11/13  
⬅️ [Data Rate & Adaptive Data Rate (ADR)](Data_Rates_ADR.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [Power, SF & range trade-off](Power_Range_Tradeoff.md)
<!-- nav:end -->
