# Device Classes A, B, C — and Which Gateway Sends the Downlink

*WAN · Book §4.3 · [p.45–49][b45] · 🎯 Core*

> **In one sentence:** Classes trade **power** for **downlink availability**: **class A** (every device) listens only in **two short windows after each uplink**, **class B** adds **beacon-scheduled** windows, **class C** listens **continuously** — and a downlink always leaves through the gateway that heard the **last uplink**.

## Class A — "All": minimal power (Figure 41 · [p.46][b46])
- **All LoRaWAN devices are class A.** A device transmits **without checking** whether a gateway is available; each uplink is followed by **two very short receive windows**.
- The server can send **one** downlink, in **RX1 or RX2, not both**.

| Window | Opens after the end of the uplink | Radio parameters |
|---|---|---|
| **RX1** | **1 s ± 20 µs** (default; NS-configurable) | **same channel, SF and BW** as the uplink |
| **RX2** | **2 s ± 20 µs** (default; NS-configurable) | **configurable but static** channel/SF/BW |

- Window duration: at least long enough to detect a **preamble** (the book: 12.25 Tsymbol); once a preamble is detected, the receiver stays on until the end of the frame.
- If a frame **for this device** arrives in RX1, **RX2 is not opened**.
- **A class A device cannot receive unless it has transmitted** → hard to reach.
- **All devices start and join the network as class A.**

## Class B — "Beacon": scheduled slots (Figure 42 · [p.47][b47])
- Behaves like class A **plus** extra receive windows **at scheduled times**.
- **Gateways transmit beacons** regularly to synchronize those windows.
- Reachable **regularly without transmitting**; consumes **more** than class A.
- Any device can switch to B if its firmware supports it; the **complete class B spec** exists since **LoRaWAN 1.0.3**.

## Class C — "Continuous": always listening (Figure 43 · [p.47–48][b47])
- Receive windows **constantly open between two uplinks**; all those RX slots use the **RX2 parameters**, except **RX1**, which behaves as in class A.
- **Always reachable**; **the most energy-consuming** class (mains-powered actuators).
- Any device can switch to C if its firmware supports it.

## Summary (Figure 44 · [p.48–49][b48])
**B and C are extensions of A** (RX1/RX2 remain). Consumption and downlink capability grow from **A → B → C**.

## Which gateway carries the downlink? (§4.3.5 · [p.49][b49])
- The device's location is not known in advance and gateways do not broadcast downlinks everywhere.
- The NS uses **the gateway that received the last uplink**; if several did, it picks the best **RSSI**.
- ⚠️ **A downlink can never reach a device that has never transmitted**, whatever its class.

## ⚠️ Traps
- RX1 follows the **uplink** parameters; RX2 is **fixed** (869.525 MHz in EU868 — see [Channels](./Channels_Frequency_Plans.md)).
- Class B/C devices **still** have RX1/RX2 after each uplink.
- The 1 s / 2 s delays are **defaults**; OTAA joins use **5 s / 6 s** ([OTAA](../Security_Activation/OTAA_Join.md)), and RXDelay/RXTimingSetupReq can change RX1.

## 🚀 Beyond the book
- Class B: **beacon period 128 s** (GPS-synchronized gateways); **ping slots** every $2^k$ s (k = 0…7, from 1 s to 128 s) negotiated with **PingSlotInfoReq**; EU868 beacons on **869.525 MHz, DR3**. Time sync via beacons or **DeviceTimeReq**.
- Class C: the device opens an RX2-parameter window **right after the uplink**, keeps it until RX1, then listens on RX2 continuously.
- **Multicast** groups (class B or C) let one downlink reach many devices (FUOTA) → [Application layer](../Frame/Application_Layer.md).

## 🔗 Links
- ← [Network architecture](./Network_Architecture.md) · → [Confirmed & unconfirmed frames](./Confirmed_Frames.md)

<!-- refs:start -->

[b45]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=45 "Book, PDF p.45"
[b46]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=46 "Book, PDF p.46"
[b47]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=47 "Book, PDF p.47"
[b48]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=48 "Book, PDF p.48"
[b49]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=49 "Book, PDF p.49"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Device classes & downlink · sheet 7/13  
⬅️ [End-devices, gateways, Network Server, Application Server, IoT platform](Network_Architecture.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [Confirmed & unconfirmed frames](Confirmed_Frames.md)
<!-- nav:end -->
