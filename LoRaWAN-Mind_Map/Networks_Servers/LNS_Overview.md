# Subject 7 — Networks, Gateways & LoRaWAN Servers — LNS (Overview & Study Guide)

*Source: Book Ch. 5 "LoRaWAN networks and LoRaWAN servers" ([p.72–78][b72]), §6.2 "Gateways and Network Server communication" ([p.82–86][b82]), Ch. 9 "Setting up your own LoRaWAN server" ([p.120–127][b120]) · LNS = LoRaWAN Network Server · p. = PDF page*

> **One sentence:** You can rely on a **public operator**, run a **private** network (own gateways + own servers) or mix both in a **hybrid** network (own gateways + cloud LNS); whatever the choice you configure **gateway → register gateway → register device → configure device**, the gateway's **packet forwarder** (Semtech UDP, deprecated; **LoRa Basics Station**, preferred) carries frames to the server as JSON, and a private LNS such as **ChirpStack** runs in **Docker** wherever the gateway can reach it.

## The storyline

```
 WHO RUNS WHAT?
   PUBLIC operator (Orange, KPN, Proximus): gateways + LNS managed · subscription (~€1–2/month/device)
   PRIVATE: own gateways + own LNS (in the gateway, on-premises licence, or open source TTS / ChirpStack)
   HYBRID: own gateways + cloud LNS (ThingPark, TTS Cloud/Community, Loriot…) ← the book's choice
   Table 22: costs · skills · coverage · uplink/downlink limits · coverage maps (TTN Mapper)
 4 CONFIGURATION STEPS
   1 gateway config (packet forwarder, NS address/ports, channels & DR) → 2 gateway registration (name, ID, region, location)
   → 3 device registration (DevEUI, version, class, RP version, plan, ABP/OTAA keys; "applications")
   → 4 device configuration (same values on both sides)
 PACKET FORWARDER = gateway software that talks to the NS (protocol NOT imposed by the spec)
   Semtech UDP (first, insecure, deprecated) · LoRa Basics Station (TLS, updates, time sync, management) · Actility LRR
   UDP protocol: PUSH_DATA [0x02 | token | 0x00 | gateway EUI | JSON rxpk] → PUSH_ACK [0x02 | token | 0x01], port 1700
 OWN SERVER
   gateway ↔ server reachability: public/public ✓ · same LAN ✓ · GW behind NAT → public server ✓ · server behind NAT ✗ (static port forwarding)
   host: gateway, PC, Raspberry Pi, VM, cloud → DOCKER + Docker Compose
   CHIRPSTACK: Gateway Bridge (PF → MQTT, UDP 1700) → Network Server → Application Server (web 8080, admin/admin) → MQTT/HTTP
```

## Table of contents

| Section | Sheets |
|---|---|
| **Who runs the network?** | [Public, private & hybrid networks](./Network_Types.md) |
| **Getting connected** | [The 4 configuration steps](./Configuration_Steps.md) · [Packet forwarders](./Packet_Forwarders.md) · [Semtech UDP protocol](./Semtech_UDP_Protocol.md) |
| **Running your own server** | [Hosting & IP reachability](./Hosting_Connectivity.md) · [ChirpStack](./ChirpStack.md) |
| **Practice** | [LNS exercises](./Self_Test/LNS_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/LNS-SelfTest-Questions.md) |

## Decision table (Table 22 · [p.74][b74])

| | **Private network** | **Operated network** |
|---|---|---|
| Subscription | none | ≈ €1.5 / month / device |
| Infrastructure | **big initial investment** (gateways, servers) | included |
| Skills | installation, administration, maintenance | everything managed by the operator |
| Coverage | **optimized to your needs** | depends on the operator; **roaming** possible |
| Uplink | unlimited within the duty cycle | limited by the subscription |
| Downlink | unlimited within the duty cycle | limited in number or pay-as-you-go |

## Take-home messages
1. Three architectures: **public**, **private**, **hybrid**; the book uses **hybrid** ([p.72–75][b72]).
2. Configuration is always the same **four steps** ([p.76][b76]).
3. The **packet forwarder** decides the gateway ↔ server protocol, and **no PF is imposed** by the spec → check NS compatibility ([p.83][b83]).
4. **Semtech UDP PF** is deprecated and insecure; **LoRa Basics Station** is the preferred choice for TTS and ChirpStack ([p.76][b76], [p.120][b120]).
5. A gateway **behind NAT** can reach a **public** server; a server **behind NAT** needs **static port forwarding** ([p.121–122][b121]).
6. **Docker** makes the LNS installation independent of OS, CPU architecture and other services ([p.122][b122]).
7. ChirpStack's **Gateway Bridge** converts any PF protocol into **MQTT** for the NS ([p.123][b123]).

## ⚠️ Traps
- The **gateway EUI** (64 bits) registers the gateway; the **DevEUI** registers the device — don't mix them.
- A gateway must use the **same frequency plan** as its NS ([p.71][b71]).
- UDP 1700 is the **gateway → Gateway Bridge** port; 8080 is the **web UI** (Application Server).
- "Private network in a gateway" is simple but **limits** the network's capabilities ([p.73][b73]).

## 🚀 For advanced users
- **ChirpStack v4** (2022) merged the Network Server and Application Server into **one `chirpstack` service** with multi-region support; the book describes **v3** (separate NS/AS containers).
- **LoRa Basics Station** = LNS protocol over **secure WebSockets** + **CUPS** (Configuration and Update Server) for credentials and firmware.
- **The Things Stack** (v3) splits into Identity Server, Gateway Server, Network Server, Application Server and Join Server; TTN v2 was shut down in 2021.
- The UDP protocol also has **PULL_DATA / PULL_ACK / PULL_RESP / TX_ACK** for downlinks (the gateway's periodic PULL_DATA keeps the NAT path open).

## 🔗 Neighbours
← [FRAME Overview](../Frame/FRAME_Overview.md) · → [APP Overview](../Data_Export/APP_Overview.md)

<!-- refs:start -->

[b71]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"
[b72]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=72 "Book, PDF p.72"
[b73]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=73 "Book, PDF p.73"
[b74]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=74 "Book, PDF p.74"
[b76]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=76 "Book, PDF p.76"
[b82]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"
[b83]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=83 "Book, PDF p.83"
[b120]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=120 "Book, PDF p.120"
[b121]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=121 "Book, PDF p.121"
[b122]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=122 "Book, PDF p.122"
[b123]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=123 "Book, PDF p.123"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › 📖 Study guide · sheet 1/9  
⬅️ [FRAME exercises](../Frame/Self_Test/FRAME_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [LNS Glossary](LNS_Glossary.md)
<!-- nav:end -->
