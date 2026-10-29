# LNS — Exercises (answers hidden: click ▸ to reveal)

*Scenario exercises on Book Ch. 5, §6.2 and Ch. 9 · the UDP capture was decoded with Python*

---

**E1 — Pick a network.** (a) A start-up with 200 devices across France and no network skills; (b) a factory with 2,000 sensors on one site, strict data policy, IT team on site; (c) a university lab with its own gateways that doesn't want to run servers. Public, private or hybrid?
<details><summary>Answer</summary>

(a) **Public operator** (coverage + no skills; subscription ≈ €1.5/month/device) · (b) **Private** (coverage optimized for the site, unlimited up/downlink within duty cycle, data stays in-house) · (c) **Hybrid** (own gateways + cloud LNS) — the book's own setup. → [Network types](../Network_Types.md)
</details>

**E2 — Cost crossover.** Operated network: €1.5 per device per month. Private: €15,000 up-front for gateways and server, then €2,000/year of maintenance. For 1,000 devices, after how many months is private cheaper? *(invented prices, for practice)*
<details><summary>Answer</summary>

Operated: €1,500/month. Private: 15,000 + 166.7·m. Equal when 1,500 m = 15,000 + 166.7 m → **m ≈ 11.3 months**. After about a year, private wins — if you have the **skills** (Table 22). → [Network types](../Network_Types.md)
</details>

**E3 — Order the steps.** Put in order: register the device · configure the gateway's packet forwarder · program the AppKey into the device · enter the gateway EUI and region in the LNS.
<details><summary>Answer</summary>

1 **configure the gateway** (PF, NS address/port, channels) → 2 **register the gateway** (name, EUI, region, location) → 3 **register the device** (DevEUI, version, class, RP version, plan, OTAA/ABP) → 4 **configure the device** (program the AppKey/JoinEUI identical to the LNS). → [4 steps](../Configuration_Steps.md)
</details>

**E4 — Decode a PUSH_DATA header.** First 12 bytes: `02 f9 30 00 b8 27 eb ff fe ae 26 f5`. Identify each field and write the PUSH_ACK the server must send.
<details><summary>Answer</summary>

Version **0x02** · token **0xF930** · identifier **0x00 = PUSH_DATA** · gateway EUI **B827EBFFFEAE26F5**. PUSH_ACK = `02 F9 30 01` (version, **same token**, identifier 0x01). → [Semtech UDP](../Semtech_UDP_Protocol.md)
</details>

**E5 — Read the rxpk.** `"freq":868.5, "datr":"SF7BW125", "lsnr":6.5, "rssi":-1, "size":18, "stat":1`. Which DR? Good link? How many bytes of user data if there are no FOpts?
<details><summary>Answer</summary>

**DR5** (SF7/125 kHz) · RSSI −1 dBm and SNR +6.5 dB → excellent (device next to the gateway) · CRC OK (`stat` 1) · 18 − 13 = **5 bytes** of user data ("Hello"). → [Semtech UDP](../Semtech_UDP_Protocol.md)
</details>

**E6 — Will it connect?** Your ChirpStack runs on a laptop at home behind a router; the gateway is installed at a client site on a 4G modem. Frames never arrive. Why, and two fixes?
<details><summary>Answer</summary>

The **server is behind NAT** (private network) → the gateway cannot initiate a connection to it. Fixes: configure **static port forwarding** (UDP 1700 → laptop) on the home router, or host the LNS on a **public server** (cloud VM). → [Hosting](../Hosting_Connectivity.md)
</details>

**E7 — ChirpStack ports.** A gateway uses the Semtech UDP PF. To which ChirpStack component and port must it send? Where do you log in, with which default credentials?
<details><summary>Answer</summary>

To the **Gateway Bridge** on **1700/udp**; the web UI is the **Application Server** on **8080/tcp**, default **admin / admin** (change it!). → [ChirpStack](../ChirpStack.md)
</details>

**E8 — Why a Gateway Bridge?** Explain in two sentences what it buys ChirpStack.
<details><summary>Answer</summary>

It **converts** each packet-forwarder protocol (UDP, Basics Station…) into one **MQTT** format, so the Network Server never deals with gateway protocols. New PFs can be supported **without touching** the NS. → [ChirpStack](../ChirpStack.md)
</details>

**E9 — ⭐ Choose the PF.** Production gateways on public 4G, TTS or ChirpStack server: which packet forwarder and why not UDP?
<details><summary>Answer</summary>

**LoRa Basics Station**: TLS-secured, authenticated gateway, remote **updates** (CUPS), **time sync**, server-pushed channel plan. UDP has **no authentication or encryption** (spoofable gateway EUI) and is **deprecated**. → [Packet forwarders](../Packet_Forwarders.md)
</details>

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Practice · sheet 9/9  
⬅️ [ChirpStack](../ChirpStack.md) · 🗺️ [LNS Overview](../LNS_Overview.md) · ➡️ [APP Overview](../../Data_Export/APP_Overview.md)
<!-- nav:end -->
