# What Changed Since the Book (2022)

*For advanced readers: what to know about the LoRaWAN ecosystem beyond the book's edition (v2, July 2022). The book itself remains the reference for every notion in this mind map.*

## Specifications (LoRa Alliance)
- Documents are named **TS** (technical specifications) and **RP** (recommendations): **TS001-1.0.4** = LoRaWAN L2 1.0.4; **RP002-1.0.x** = Regional Parameters (versioned independently of the L2 version); **TS002** Backend Interfaces (NS ↔ JS ↔ AS, roaming); **TS003–TS006** FUOTA packages; **TS011 Relay** (a relay device extends coverage to devices out of gateway reach); **TS013** Payload Codec API.
- **LoRaWAN 1.1** is now supported by the main network servers; its key hierarchy (NwkKey/AppKey, FNwkSIntKey, SNwkSIntKey, NwkSEncKey) is summarized in [Session keys](./Security_Activation/Session_Keys.md).
- New radio options in the Regional Parameters: **LR-FHSS** (Long Range – Frequency Hopping Spread Spectrum, EU868 DR8–DR11, very high capacity, used for satellite IoT) and the **ISM2400** (LoRa 2.4 GHz) region.

## Network servers & gateways
- **The Things Network** runs **The Things Stack v3** (v2 retired in 2021); fair-use policy unchanged in spirit (30 s uplink airtime and 10 downlinks per day per device).
- **ChirpStack v4** (2022) merged the NS and AS into **one service** with **multi-region** support; MQTT topics `application/{application_id}/device/{dev_eui}/event/up`.
- **LoRa Basics Station** is the standard gateway protocol (secure WebSockets + CUPS); the Semtech UDP forwarder is legacy.
- **Packet Broker** and the Backend Interfaces enable **roaming/peering** between networks.

## Devices
- **STM32WL**-based modules (RAK3172, LoRa-E5…) have become the default way to build devices; Semtech's **LR11xx** adds GNSS/Wi-Fi scanning for geolocation; newer stacks include **LoRa Basics Modem**, **RadioLib**, and Zephyr's LoRaWAN subsystem.

## Data side
- **MQTT 5** (Clean Start + Session Expiry instead of cleanSession) and **webhooks** are the norm; InfluxDB moved to 2.x/3.x APIs.

## 🔗 Links
← [Acronyms](./Acronyms.md) · → [IOT Overview](./IoT_LPWAN/IOT_Overview.md) · [Start here](./Start_Here.md)

<!-- nav:start -->

---
📍 **0 · Start here** · sheet 4/4  
⬅️ [Acronyms A–Z](Acronyms.md) · 🗺️ [How to use this map](Start_Here.md) · ➡️ [IOT Overview](IoT_LPWAN/IOT_Overview.md)
<!-- nav:end -->
