# Network Architecture: End-Devices, Gateways, NS, AS, IoT Platform

*WAN · Book §4.2–4.2.6 · [p.38–43][b38] · 🎯 Core*

> **In one sentence:** End-devices broadcast over LoRa to **every gateway in range**; gateways **forward everything** over IP to the **Network Server**, which **removes duplicates** and **authenticates** frames before handing them to the **Application Server**, which **decrypts** the data for the **IoT platform** and the user.

## The chain (Figure 30 · [p.39][b39])
```
 Devices ─LoRa─► Gateways ─Internet─► Network Server ─► Application Server ─Internet─► IoT platform ─► User
                                     └──────────── "LoRaWAN server" ────────────┘
```
The devices, gateways, NS and AS are the **heart** of LoRaWAN; the IoT platform and the user connection are "just a **classic web service**".

## Roles

| Element | Role | Book |
|---|---|---|
| **End-device** | low power, small, low cost + LoRa transceiver; **not tied to one gateway**: **all gateways in coverage** receive and process its messages. Makers: ATIM, nke-WATTECO, adeunis, Abeeway… | [p.39][b39] |
| **Gateway** | listens to **all channels and all SFs at the same time**; forwards each frame over the Internet to the **NS configured in it**; backhaul Wi-Fi, 3G/4G/5G, Ethernet, LTE-M…; unique **64-bit EUI** used to register it | [p.40][b40] |
| **Network Server** | **removes duplicates** (several gateways may forward the same frame); **authenticates** with the 128-bit AES **NwkSKey** (authentication, **not** encryption); **drops** frames that fail; forwards the rest to the AS | [p.40–41][b40] |
| **Application Server** | receives **encrypted** messages and **decrypts** them with the 128-bit AES **AppSKey** | [p.41][b41] |
| **IoT platform** | user application interface: **connector** to the AS (**HTTP or MQTT**, secure versions **HTTPS/MQTTS** in production) · **database** · **dashboard** (web or mobile) | [p.41–42][b41] |

- Traffic is **mostly uplink**; downlink is possible (see [classes](./Device_Classes.md)).
- **"LoRaWAN server" = NS + AS** — a term of the book, **not** of the LoRa Alliance, used to combine authentication and encryption ([p.42][b42]).
- Keys: **NwkSKey** for device ↔ NS **authentication**; **AppSKey** for device ↔ AS **encryption** → [Session keys](../Security_Activation/Session_Keys.md). Running NS and AS in the same place loses **end-to-end security** → [E2E](../Security_Activation/End_to_End_Security.md).

## ⚠️ Traps
- **Gateways don't decrypt, don't authenticate, don't know the keys**: they are transparent radio ↔ IP bridges.
- **Deduplication is done by the NS**, not by the gateways.
- A device is not "connected to" a gateway — there is **no association** with a gateway in LoRaWAN.

## 🚀 Beyond the book
- Topology: **star of stars** (devices ↔ gateways star, gateways ↔ NS star).
- A third server, the **Join Server (JS)**, holds the root keys and runs the OTAA join (1.0.4/1.1, Backend Interfaces) → [OTAA](../Security_Activation/OTAA_Join.md).
- The NS also handles **MAC commands, ADR, downlink scheduling and gateway selection** — it is the "brain" of the network.
- Multi-gateway reception enables **geolocation by TDoA** with gateways that provide fine timestamps.

## 🔗 Links
- ← [LoRa vs LoRaWAN](./LoRa_vs_LoRaWAN.md) · → [Classes A, B, C](./Device_Classes.md) · [Network types](../Networks_Servers/Network_Types.md)

<!-- refs:start -->

[b38]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=38 "Book, PDF p.38"
[b39]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=39 "Book, PDF p.39"
[b40]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=40 "Book, PDF p.40"
[b41]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=41 "Book, PDF p.41"
[b42]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=42 "Book, PDF p.42"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Network architecture · sheet 6/13  
⬅️ [LoRa vs LoRaWAN](LoRa_vs_LoRaWAN.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [Classes A, B, C](Device_Classes.md)
<!-- nav:end -->
