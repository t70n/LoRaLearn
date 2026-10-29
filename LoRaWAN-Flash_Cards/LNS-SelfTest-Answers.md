# Subject 7 — Self-Test Answers: Networks, Gateways & LoRaWAN Servers (LNS)

*Questions: [LNS-SelfTest-Questions.md](LNS-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. Network Types
📖 Review: [LNS Overview](../LoRaWAN-Mind_Map/Networks_Servers/LNS_Overview.md) · [Public, private & hybrid networks](../LoRaWAN-Mind_Map/Networks_Servers/Network_Types.md)

### LNS-ST-01
**Public operator** networks, **private** networks, and **hybrid** networks (only part of the infrastructure is yours) [p.72][b72].

### LNS-ST-02
The operator manages the **gateways and the LoRaWAN server**; the user takes care of the **end-devices** and the **user application (IoT platform)** [p.72][b72].

### LNS-ST-03
**Buy a subscription → register the devices** on the operator platform (Orange "Live Objects", Objenious "Spot") **→ activate them → retrieve the data** on the operator platform **→ redirect it** to an IoT platform [p.72][b72].

### LNS-ST-04
- **LNS inside a gateway**: Kerlink **Wanesy SPN**.
- **On-premises licence**: Actility, Kerlink Wanesy WMC, TTI **The Things Stack Enterprise**, ResIOT.
- **Free and open source**: **The Things Stack**, **ChirpStack**.

[p.73–74][b73]

### LNS-ST-05
Everything is in one package, which is simple, but it **considerably limits the network's capabilities** [p.73][b73].

### LNS-ST-06
**Your own gateways** (you manage the coverage) + a **cloud-hosted LoRaWAN server** from a provider (limited investment and maintenance). Cloud: **Actility ThingPark Enterprise**, Kerlink Wanesy MaaS, **TTS Enterprise (Cloud)**, Loriot, ResIOT. Free tiers: **ThingPark Community**, **The Things Stack Community Edition** [p.74–75][b74].

### LNS-ST-07
- **Costs**: private = no subscription but a **big initial investment**; operated ≈ **€1.5/month/device**, infrastructure included.
- **Skills**: private needs installation/administration/maintenance skills; operated = all managed.
- **Coverage**: private = **optimized to needs**; operated = depends on the operator, **roaming** possible.
- **Downlink**: private = **unlimited** within the duty cycle; operated = **limited** or pay-as-you-go.

[p.74][b74]

### LNS-ST-08
Public: the **operator's website**. Community (TTN): **TTN Mapper** — a device with a **GPS** sends frames and each received frame records its position on a map [p.76][b76].

---

## 2. Configuration Steps
📖 Review: [The 4 configuration steps](../LoRaWAN-Mind_Map/Networks_Servers/Configuration_Steps.md)

### LNS-ST-09
(1) **Gateway configuration** → (2) **gateway registration** on the LNS → (3) **device registration** on the LNS → (4) **device configuration** [p.76][b76].

### LNS-ST-10
The **type of packet forwarder**, the **IP address of the Network Server** (and its TCP/UDP ports), and the **channel list with its data rates** [p.76][b76].

### LNS-ST-11
Such a PF already contains the **server address and port**, and the **channel plan** is often exchanged when the gateway connects → you only **install the PF**. Actility requires its **LRR** PF and offers a gateway image with LRR preconfigured (e.g. for a Kerlink iBTS compact) [p.77][b77].

### LNS-ST-12
**Name**, **ID** (gateway EUI), **region** (frequency band) and, optionally, **location** [p.77][b77].

### LNS-ST-13
A **group of devices** of one use case, so the administrator can apply settings to the whole fleet: e.g. a **script that decodes the payload into JSON** and a **connection pushing data to an IoT platform** [p.77][b77].

### LNS-ST-14
**DevEUI**, **name**, **LoRaWAN version**, **device class**, **Regional Parameters version**, **frequency plan**, **activation mode** [p.77–78][b77]. For a basic test with an unknown version, **1.0.0** is safe.

### LNS-ST-15
JoinEUI **00 00 00 00 00 00 00 00** (no Join Server), and **generate an AppKey** in the server and program it into the device [p.78][b78].

---

## 3. Packet Forwarders and the Semtech UDP Protocol
📖 Review: [Packet forwarders](../LoRaWAN-Mind_Map/Networks_Servers/Packet_Forwarders.md) · [Semtech UDP protocol](../LoRaWAN-Mind_Map/Networks_Servers/Semtech_UDP_Protocol.md)

### LNS-ST-16
The **software on every gateway** that carries the received frames to the Network Server (and downlinks back). **No**: many exist and none is imposed — **check that your NS supports it** [p.82–83][b82].

### LNS-ST-17
- **Semtech UDP**: the first widely used; only forwards up/downlink data; **non-secure**; **deprecated**.
- **LoRa Basics Station**: Semtech's new PF with **TLS**, gateway **software update**, **time synchronization**, **gateway management**.
- **Actility LRR**: Actility's **secure**, feature-rich PF.

[p.83][b83]

### LNS-ST-18
Byte 0 **protocol version 0x02** · bytes 1–2 **random token** · byte 3 **PUSH_DATA identifier 0x00** · bytes 4–11 **gateway unique identifier** (EUI) · bytes 12–end **JSON object** [p.84][b84].

### LNS-ST-19
Byte 0 **0x02** · bytes 1–2 **the same token** as the PUSH_DATA it acknowledges · byte 3 **PUSH_ACK identifier 0x01** [p.86][b86].

### LNS-ST-20
`tmst` gateway's internal **µs timestamp** · `freq` **frequency** (MHz) · `stat` **CRC status** (1 = OK) · `datr` **data rate** ("SF7BW125") · `lsnr` **SNR** · `rssi` **RSSI** · `size` **PHY payload size** · `data` **PHY payload in Base64** [p.85][b85].

---

## 4. Your Own Server: Hosting and Docker
📖 Review: [Hosting & IP reachability](../LoRaWAN-Mind_Map/Networks_Servers/Hosting_Connectivity.md)

### LNS-ST-21
Work: both on the **public Internet**; both in the **same private network**; **gateway behind a router (NAT) → public server** (port translation, then the server can answer). Needs **static port translation**: a **server in a private network** reached from a public gateway (or from another private network) [p.120–122][b120].

### LNS-ST-22
Any four of: **the gateway itself**, a **local PC**, an **external computer** (Raspberry Pi), a **virtual machine**, a **provider's server** (OVH, AWS…) [p.122][b122].

### LNS-ST-23
Containers make the install **independent of the host OS**, of the **hardware architecture** (ARM, x86) and of the **other services**, without managing per-OS dependencies and libraries [p.122][b122].

---

## 5. ChirpStack
📖 Review: [ChirpStack](../LoRaWAN-Mind_Map/Networks_Servers/ChirpStack.md) · [LNS exercises](../LoRaWAN-Mind_Map/Networks_Servers/Self_Test/LNS_Exercises.md)

### LNS-ST-24
**Gateway Bridge**, **Network Server**, **Application Server**. The Gateway Bridge **converts the packet-forwarder protocols** (Semtech UDP, Basics Station) into a **common MQTT** protocol for the NS, so new PFs don't impact the NS [p.123][b123].

### LNS-ST-25
**1700/udp** → the **Gateway Bridge** (gateways using the UDP PF send there) · **8080/tcp** → the **Application Server** web interface [p.124][b124]. Each NS also listens on its own port (8000, 8001…) for the AS [p.126][b126].

### LNS-ST-26
A ready-to-run Raspberry Pi image with an **open-source Linux-based embedded OS** for various gateway boards (SX1301 CoreCell, IMST, RAK, RisingHF…) **plus a Gateway Bridge, Network Server and Application Server** — a one-box solution [p.125][b125].

### LNS-ST-27
The **Application Server connects to several Network Servers**, **one per region** (EU868 on 8000/tcp, US915 on 8001/tcp), fed by the Gateway Bridge; devices are organized with a **service profile** and **applications** [p.125–126][b125].

### LNS-ST-28
⭐ v4 (2022) merges the **NS and AS into one `chirpstack` service** that handles **several regions in one instance**; MQTT topics became `application/{application_id}/device/{dev_eui}/event/up`; the Gateway OS is now based on **OpenWrt**.

### LNS-ST-29
⭐ UDP has **no authentication and no encryption**: anyone can send PUSH_DATA with a forged gateway EUI, and the metadata travels in clear. **Basics Station** uses **TLS-secured WebSockets** (LNS protocol) with per-gateway credentials, plus **CUPS** for credentials and firmware updates.

### LNS-ST-30
⭐ The gateway periodically sends **PULL_DATA** (answered by **PULL_ACK**): this keep-alive **opens the NAT mapping**, so the server can push **PULL_RESP** with a `txpk` JSON (the downlink to transmit); the gateway reports with **TX_ACK**.

---

## 6. Scenarios
📖 Review: [Semtech UDP protocol](../LoRaWAN-Mind_Map/Networks_Servers/Semtech_UDP_Protocol.md) · [Hosting & IP reachability](../LoRaWAN-Mind_Map/Networks_Servers/Hosting_Connectivity.md) · [Network types](../LoRaWAN-Mind_Map/Networks_Servers/Network_Types.md)

### LNS-ST-31
Version **0x02** · token **0xF930** · identifier **0x00 = PUSH_DATA** · gateway EUI **B827EBFFFEAE26F5**. PUSH_ACK = **`02 F9 30 01`**: version, the **same token**, identifier 0x01 [p.84–86][b84].

### LNS-ST-32
The **server is in a private network** behind NAT, so the gateway cannot open a connection to it. Fixes: configure **static port forwarding** (UDP 1700 → the laptop) on the home router, or host the server on a **public machine** (cloud VM) [p.121–122][b121].

### LNS-ST-33
(a) **Public operator**: coverage and no skills needed. (b) **Private**: coverage optimized for the site, unlimited traffic within the duty cycle, data kept in-house. (c) **Hybrid**: own gateways + cloud LNS — the book's own setup [p.72–75][b72].

---

## 7. Multiple Choice
📖 Review: [LNS Overview](../LoRaWAN-Mind_Map/Networks_Servers/LNS_Overview.md)

### LNS-MC-01
**Key:** A F · B T · C T · D T
- **A — False.** The **operator** manages the gateways [p.72][b72].
- **B, C — True.** [p.74–75][b74].
- **D — True.** Table 22 [p.74][b74].

### LNS-MC-02
**Key:** A F · B T · C T · D F
- **A — False.** It is **non-secure** [p.83][b83].
- **B — True.** [p.83][b83].
- **C — True.** [p.86][b86].
- **D — False.** No PF is imposed [p.83][b83].

### LNS-MC-03
**Key:** A T · B T · C F · D T
- **A, B — True.** [p.124][b124].
- **C — False.** It converts them into **MQTT** [p.123][b123].
- **D — True.** [p.125][b125].

<!-- refs:start -->

[b72]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=72 "Book, PDF p.72"
[b73]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=73 "Book, PDF p.73"
[b74]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=74 "Book, PDF p.74"
[b76]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=76 "Book, PDF p.76"
[b77]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=77 "Book, PDF p.77"
[b78]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=78 "Book, PDF p.78"
[b82]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"
[b83]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=83 "Book, PDF p.83"
[b84]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=84 "Book, PDF p.84"
[b85]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=85 "Book, PDF p.85"
[b86]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=86 "Book, PDF p.86"
[b120]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=120 "Book, PDF p.120"
[b121]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=121 "Book, PDF p.121"
[b122]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=122 "Book, PDF p.122"
[b123]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=123 "Book, PDF p.123"
[b124]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=124 "Book, PDF p.124"
[b125]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=125 "Book, PDF p.125"
[b126]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=126 "Book, PDF p.126"

<!-- refs:end -->
