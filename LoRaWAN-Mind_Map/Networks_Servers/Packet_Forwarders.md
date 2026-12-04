# Packet Forwarders

*LNS · Book §6.2–6.2.1, §5.2.1, §9.1.2 · [p.82–83][b82] · [p.76][b76] · [p.120][b120] · 🎯 Core*

> **In one sentence:** A gateway turns **LoRa radio frames into IP packets** (PHY payload in Base64 + radio metadata in JSON); the program doing it, the **packet forwarder**, defines the gateway ↔ server protocol — **Semtech UDP** (first, insecure, deprecated), **LoRa Basics Station** (secure, preferred), **Actility LRR**, **Loriot**… — and since the specification imposes none, you must check what your NS supports.

## The gateway's two interfaces (Figure 95 · [p.82][b82])
- **Radio interface** — receives the LoRaWAN frame, extracts the **PHY payload** (often in **Base64**) and the transmission parameters: **SF, bandwidth, RSSI, Time on Air**…
- **IP interface** — sends all of it in an **IP packet**, in **JSON** text format, to the Network Server.

## The main packet forwarders (Figure 96 · [p.83][b83])

| Packet forwarder | Notes |
|---|---|
| **Semtech UDP Packet Forwarder** | first widely used; **only** forwards uplink and downlink data; **non-secure**; **deprecated** — still supported by **ChirpStack**, supported by **The Things Stack** but to be **removed** |
| **LoRa Basics™ Station** | Semtech's new PF: **TLS**, gateway **software update**, **time synchronization**, **gateway management**… |
| **ThingPark LRR** (Long Range Relay) | **Actility**'s PF: secure, many functions |
| **LORIOT Packet Forwarder** | Loriot's own PF |

- "It is **mandatory to check** if the Packet Forwarder is supported by the Network Server" — many exist, **none is imposed** by the specification ([p.83][b83]).
- For **ChirpStack and The Things Stack**, **Basics Station is the preferred** deployment choice; **UDP** remains available for **development** ([p.120][b120]).
- Despite its shortcomings, the UDP PF is great for **education**: its traffic is easy to analyse → [Semtech UDP protocol](./Semtech_UDP_Protocol.md).

## ⚠️ Traps
- The PF is about **gateway ↔ server**; it has nothing to do with the device's LoRaWAN stack.
- A gateway with the wrong PF (or wrong server address/port) receives frames but **nothing reaches the NS**.

## 🚀 Beyond the book
- **Basics Station** speaks the **LNS protocol over secure WebSockets** (wss) and fetches its configuration, credentials and firmware from a **CUPS** server; the server sends it the channel plan ("router config"), so no manual channel list.
- **Why UDP is insecure**: no authentication of the gateway (anyone can send PUSH_DATA with a forged gateway EUI) and no encryption of the metadata.
- **ChirpStack MQTT Forwarder** (v4 era) runs on the gateway and publishes directly to MQTT.

## 🔗 Links
- ← [Configuration steps](./Configuration_Steps.md) · → [Semtech UDP protocol](./Semtech_UDP_Protocol.md) · related: [JSON & Base64](../Frame/JSON_Base64.md)

<!-- refs:start -->

[b76]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=76 "Book, PDF p.76"
[b82]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"
[b83]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=83 "Book, PDF p.83"
[b120]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=120 "Book, PDF p.120"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Getting connected · sheet 5/9  
⬅️ [The 4 configuration steps](Configuration_Steps.md) · 🗺️ [LNS Overview](LNS_Overview.md) · ➡️ [Semtech UDP protocol: PUSH_DATA / PUSH_ACK](Semtech_UDP_Protocol.md)
<!-- nav:end -->
