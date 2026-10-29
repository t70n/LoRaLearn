# LNS Glossary — networks, gateways & LoRaWAN servers

*Every term of Book Ch. 5, §6.2 and Ch. 9, compact.*

## 1 · Network types — [§5.1 p.72–76][b72]
- **LNS** — LoRaWAN Network Server (in practice NS + AS, the book's "LoRaWAN server").
- **Public (operated) network** — nationwide network of an operator (Orange, KPN, Proximus…); the operator manages gateways and LNS; the user subscribes.
- **Operator platform** — where devices are registered and data retrieved (Orange "Live Objects", Objenious "Spot").
- **Private network** — own gateways **and** own LNS (administered by you).
- **LNS in the gateway** — a private network packaged in one gateway (e.g. Kerlink **Wanesy SPN**); simple but limited.
- **On-premises licence** — commercial LNS installed on your own infrastructure (Actility, Kerlink Wanesy WMC, TTI The Things Stack Enterprise, ResIOT).
- **Open-source LNS** — **The Things Stack** and **ChirpStack**.
- **Hybrid network** — own gateways + **cloud-hosted LNS** from a provider (ThingPark Enterprise, Wanesy Management as a Service, TTS Enterprise Cloud, Loriot, ResIOT); free tiers: ThingPark Community, **TTS Community Edition**.
- **Roaming** — another operator's gateways carry your traffic.
- **Coverage map** — operator websites; community: **TTN Mapper** (GPS device + received frames → map).
- **LoRaWAN operators (2022)** — 165 operators in 171 countries.

## 2 · Configuration — [§5.2 p.76–78][b76]
- **Gateway configuration** — packet forwarder type, NS IP address and ports, channel list and DR.
- **Gateway registration** — name, ID (EUI), region (frequency band), location (optional).
- **Device registration** — DevEUI, name, LoRaWAN version, class, Regional Parameters version, frequency plan, activation mode (+ ABP or OTAA values).
- **Application** — group of devices sharing settings: **payload decoder** script (→ JSON), **integration** to an IoT platform.
- **Pre-provisioned device** — keys already set by the manufacturer.
- **LRR (Long Range Relay)** — Actility's packet forwarder; provided in gateway images (e.g. Kerlink iBTS compact).

## 3 · Gateway ↔ NS — [§6.2 p.82–86][b82]
- **Packet Forwarder** — gateway software that sends received frames (and gets downlinks) to/from the NS.
- **Semtech UDP Packet Forwarder** — first widely used PF; **UDP**, **no security**, few functions, **deprecated**; still handy for teaching.
- **LoRa Basics Station** — Semtech's newer PF: **TLS**, gateway **software update**, **time synchronization**, **gateway management**.
- **PUSH_DATA** — UDP frame gateway → server: version 0x02 · random token · identifier 0x00 · gateway EUI · JSON.
- **PUSH_ACK** — server → gateway: version 0x02 · same token · identifier 0x01.
- **rxpk** — JSON array of received packets: tmst, chan, rfch, freq, stat, modu, datr, codr, lsnr, rssi, size, data.
- **UDP port 1700** — usual port of the Semtech UDP protocol.

## 4 · Own server — [Ch. 9 p.120–127][b120]
- **Port translation (NAT)** — lets a gateway on a private network reach a public server; the reverse direction needs **static** port forwarding.
- **Host** — machine running the LNS: the gateway, a PC, a Raspberry Pi, a VM, a cloud server (OVH, AWS…).
- **Docker / Docker Compose** — containers that make services independent of the host OS, hardware (ARM, x86) and other services.
- **ChirpStack** — open-source LNS: **Gateway Bridge**, **Network Server**, **Application Server**.
- **Gateway Bridge** — converts packet-forwarder protocols (UDP, Basics Station) into **MQTT** for the NS; listens on **1700/udp**.
- **Application Server web UI** — port **8080/tcp**, default login **admin / admin**.
- **chirpstack-gateway-os-full** — ready-to-run Raspberry Pi image: gateway OS + Gateway Bridge + NS + AS.
- **Service profile** — ChirpStack settings applied to the devices of an organization on a NS.

<!-- refs:start -->

[b72]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=72 "Book, PDF p.72"
[b76]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=76 "Book, PDF p.76"
[b82]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"
[b120]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=120 "Book, PDF p.120"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › 📖 Study guide · sheet 2/9  
⬅️ [LNS Overview](LNS_Overview.md) · ➡️ [Public, private & hybrid networks](Network_Types.md)
<!-- nav:end -->
