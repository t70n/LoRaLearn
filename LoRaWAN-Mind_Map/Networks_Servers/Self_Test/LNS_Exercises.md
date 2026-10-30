# LNS — Exercises (answers hidden: click ▸ to reveal)

*Scenario exercises on networks, gateways and servers · the gateway capture was decoded with Python*

---

**E1 — Pick a network.** (a) A start-up with 200 devices across France and no network skills; (b) a factory with 2,000 sensors on one site, strict data policy, IT team on site; (c) a university lab with its own gateways that doesn't want to run servers. Public, private or hybrid?
<details><summary>Answer</summary>

(a) **Public operator** (coverage + no skills; subscription ≈ €1.5/month/device) · (b) **Private** (coverage optimized for the site, unlimited up/downlink within duty cycle, data stays in-house) · (c) **Hybrid** (own gateways + cloud LNS). → [Network types](../Network_Types.md)
</details>

**E2 — Cost crossover.** Operated network: €1.5 per device per month. Private: €15,000 up-front for gateways and server, then €2,000/year of maintenance. For 1,000 devices, after how many months is private cheaper? *(invented prices, for practice)*
<details><summary>Answer</summary>

Operated: €1,500/month. Private: 15,000 + 166.7·m. Equal when 1,500 m = 15,000 + 166.7 m → **m ≈ 11.3 months**. After about a year, private wins — if you have the **skills**. → [Network types](../Network_Types.md)
</details>

**E3 — Order the steps.** Put in order: register the device · configure the gateway's packet forwarder · program the AppKey into the device · enter the gateway EUI and region in the LNS.
<details><summary>Answer</summary>

1 **configure the gateway** (PF, NS address/port, channels) → 2 **register the gateway** (name, EUI, region, location) → 3 **register the device** (DevEUI, version, class, RP version, plan, OTAA/ABP) → 4 **configure the device** (program the AppKey/JoinEUI identical to the LNS). → [4 steps](../Configuration_Steps.md)
</details>

**E4 — Decode a gateway message.** A Semtech UDP message starts `02 f9 30 00 b8 27 eb ff fe ae 26 f5`: version (1 byte), token (2), identifier (1, 00 = PUSH_DATA), gateway EUI (8). Identify each field and write the acknowledgment, which has the version, the same token and identifier 01.
<details><summary>Answer</summary>

Version **0x02** · token **0xF930** · identifier **0x00 = PUSH_DATA** · gateway EUI **B827EBFFFEAE26F5**. PUSH_ACK = `02 F9 30 01` (version, **same token**, identifier 0x01). → [Semtech UDP](../Semtech_UDP_Protocol.md)
</details>

**E5 — Read the rxpk.** `"freq":868.5, "datr":"SF7BW125", "lsnr":6.5, "rssi":-1, "size":18, "stat":1`. Which DR? Good link? How many bytes of user data if there are no FOpts?
<details><summary>Answer</summary>

**DR5** (SF7/125 kHz) · RSSI −1 dBm and SNR +6.5 dB → excellent (device next to the gateway) · CRC OK (`stat` 1) · 18 − 13 = **5 bytes** of user data ("Hello"). → [Semtech UDP](../Semtech_UDP_Protocol.md)
</details>

**E6 — Will it connect?** Your LoRaWAN server runs on a laptop at home behind a router; the gateway is installed at a client site on a 4G modem. Frames never arrive. Why, and two fixes?
<details><summary>Answer</summary>

The **server is behind NAT** (private network) → the gateway cannot initiate a connection to it. Fixes: configure **static port forwarding** (UDP 1700 → laptop) on the home router, or host the LNS on a **public server** (cloud VM). → [Hosting](../Hosting_Connectivity.md)
</details>

**E7 — Two paths.** In a self-hosted setup, gateways send UDP to port 1700 and the web interface is on TCP port 8080. The interface opens fine, but the gateway never appears. What do you check?
<details><summary>Answer</summary>

The web port says nothing about the gateway path: check that **UDP 1700** is open and reachable (firewall, port forwarding), that the gateway has the right **address and port**, and that it is **registered** with the right ID. → [Hosting](../Hosting_Connectivity.md)
</details>

**E8 — Why a bridge?** Some LoRaWAN servers put a bridge component between the gateways and the Network Server. What does that buy?
<details><summary>Answer</summary>

It **converts** each packet-forwarder protocol (UDP, Basics Station…) into one **MQTT** format, so the Network Server never deals with gateway protocols. New PFs can be supported **without touching** the NS. → [ChirpStack](../ChirpStack.md)
</details>

**E9 — Choose the packet forwarder.** Your production gateways connect over public 4G. Which kind of packet forwarder do you pick, and why not plain UDP?
<details><summary>Answer</summary>

**LoRa Basics Station**: TLS-secured, authenticated gateway, remote **updates** (CUPS), **time sync**, server-pushed channel plan. UDP has **no authentication or encryption** (spoofable gateway EUI) and is **deprecated**. → [Packet forwarders](../Packet_Forwarders.md)
</details>

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Practice · sheet 9/9  
⬅️ [ChirpStack](../ChirpStack.md) · 🗺️ [LNS Overview](../LNS_Overview.md) · ➡️ [APP Overview](../../Data_Export/APP_Overview.md)
<!-- nav:end -->
