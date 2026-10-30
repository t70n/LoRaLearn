# Subject 7 — Self-Test Answers: Networks, Gateways & LoRaWAN Servers (LNS)

*Questions: [LNS-SelfTest-Questions.md](LNS-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. Who Runs the Network?
📖 Review: [Public, private & hybrid networks](../LoRaWAN-Mind_Map/Networks_Servers/Network_Types.md) · [LNS Overview](../LoRaWAN-Mind_Map/Networks_Servers/LNS_Overview.md)

### LNS-ST-01
It comes down to **who runs what**. **Public**: an operator runs gateways and servers. **Private**: you run both. **Hybrid**: you run the gateways, and a provider runs the servers in the cloud.

### LNS-ST-02
When you have **many devices on a site**, a need for coverage exactly where the operator has none (basements, remote sites), **heavy or frequent traffic**, or data that must stay in-house, and the skills to run it.

### LNS-ST-03
You control **coverage** by placing your own gateways, while someone else handles the **hard part**: running, securing and updating servers. Investment and maintenance stay limited.

### LNS-ST-04
**Scale and resilience**: coverage stops at that gateway, there is no deduplication across gateways or best-gateway choice, and if it fails, everything stops.

### LNS-ST-05
Uplink capacity scales with channels and gateways; **downlink doesn't**. Each downlink makes a gateway deaf for its duration, so it costs the network much more.

### LNS-ST-06
A visiting device only transmits on channels it knows. If the local network's gateways listen on **the same channels**, they can receive its frames and pass them to the device's home network.

### LNS-ST-07
(a) **Public**: nationwide coverage, nothing to run. (b) **Private**: site-focused coverage, no per-device fee, data stays in-house. (c) **Hybrid**: own gateways, cloud servers.

### LNS-ST-08
Operator: €1,500 per month; private: €15,000 + €167 per month. They cross after about **11 months**. It leaves out **skills and staff time**, and the operator's coverage outside your site.

### LNS-ST-09
A **mix**: public networks with roaming for moving containers, since nobody can cover whole countries alone, and private or hybrid gateways in warehouses for dense, reliable indoor coverage. Devices should be OTAA, so that they can change network cleanly.

### LNS-ST-10
The dot records one frame received by one device, perhaps on a car roof at high SF, with a good antenna. Your device may be **indoors, with a small antenna, at a different SF**, so the link may have tens of dB less budget. Only a test on site proves coverage.

---

## 2. Getting Connected
📖 Review: [The 4 configuration steps](../LoRaWAN-Mind_Map/Networks_Servers/Configuration_Steps.md)

### LNS-ST-11
(1) The **gateway** is configured to talk to the server. (2) The **server knows the gateway**. (3) The **server knows the device** and its identity and keys. (4) The **device** holds the same identity and keys.

### LNS-ST-12
The server must recognize its identifiers and hold **the same keys**, otherwise it can't authenticate the frames, and it will reject them or never answer a join.

### LNS-ST-13
So that a whole fleet shares settings: the same **payload decoder** and the same **integration** to a platform. Otherwise each device would be configured separately.

### LNS-ST-14
The server must speak **exactly the device's dialect**: frame details, MAC commands, channels and timing. A wrong setting can cause failed joins, ignored commands or missed downlinks.

### LNS-ST-15
The radio link works, so the problem is on the server side: the device **isn't registered**, its **DevEUI, JoinEUI or AppKey doesn't match** (MIC fails), or a previously used **DevNonce** is rejected.

### LNS-ST-16
This is a radio problem: **frequency plan** mismatch between device and gateway, device **out of range** or badly antennaed, or a gateway not listening on those channels.

### LNS-ST-17
At the server's logic: **wrong keys or address** (MIC failure), or a **frame counter** lower than expected, typically after a device reset.

---

## 3. Gateways and Packet Forwarders
📖 Review: [Packet forwarders](../LoRaWAN-Mind_Map/Networks_Servers/Packet_Forwarders.md) · [Semtech UDP protocol](../LoRaWAN-Mind_Map/Networks_Servers/Semtech_UDP_Protocol.md)

### LNS-ST-18
The software on the gateway that **turns received radio frames into IP messages** to the server, and downlink requests into radio frames. Without it, the gateway has no link to the network.

### LNS-ST-19
Several gateway protocols exist, so you must **check that your gateway software and your server are compatible** before deploying.

### LNS-ST-20
Payloads are protected, but the **gateway link isn't**: gateways aren't authenticated, so anyone could inject traffic or pose as a gateway, and metadata travels in clear. There is also no way to manage or update the gateway.

### LNS-ST-21
**Remote configuration, firmware updates and time synchronization.** Gateways are on roofs and masts, so being able to manage them remotely saves truck rolls.

### LNS-ST-22
UDP gives no delivery guarantee or ordering. The token **links each acknowledgment to its message**, so the gateway knows what was received.

### LNS-ST-23
Version **02**, token **F930**, type **data**, gateway **B827EBFFFEAE26F5**. Acknowledgment: **`02 F9 30 01`**.

### LNS-ST-24
The device is **very close** (extremely strong and clean), at the **fastest SF**. The frame arrived intact, with **5 bytes** of user data. It could also lower its transmit power.

### LNS-ST-25
The gateway **opens the path from inside**: a periodic keep-alive message (or a persistent connection) keeps a NAT mapping alive, and the server replies through that hole. The server never needs to connect inward.

---

## 4. Running Your Own Server
📖 Review: [Hosting & IP reachability](../LoRaWAN-Mind_Map/Networks_Servers/Hosting_Connectivity.md) · [ChirpStack](../LoRaWAN-Mind_Map/Networks_Servers/ChirpStack.md) · [LNS exercises](../LoRaWAN-Mind_Map/Networks_Servers/Self_Test/LNS_Exercises.md)

### LNS-ST-26
A NAT router lets **outbound** connections through and matches the replies. An inbound connection from the Internet arrives with no mapping, so the router doesn't know where to send it, unless a **static port forward** is configured.

### LNS-ST-27
The server sits **behind NAT**, so the gateway can't initiate a connection to it. Fixes: set up **port forwarding** on the router, or host the server on a **machine with a public address** such as a cloud VM.

### LNS-ST-28
The server consists of several services with many dependencies. Containers make them **independent of the host's OS, CPU architecture and other software**, so the same setup runs on a PC, a Raspberry Pi or a cloud VM.

### LNS-ST-29
The bridge translates each gateway protocol into **one common internal format**, so the Network Server never deals with gateway protocols. A new protocol only requires a change in the bridge.

### LNS-ST-30
That the web port says nothing about the gateway path: check that **UDP 1700** is open and reachable (firewall, port forwarding), that the gateway has the right **address and port**, and that it is **registered** with the right ID.

### LNS-ST-31
**On the gateway**: simple, self-contained, works offline, but one point of failure, no multi-gateway view, and limited capacity. **In the cloud**: scalable, handles many gateways and sites, but needs connectivity, and has ongoing cost and security work.

### LNS-ST-32
The **separation of duties**: the same system holds both the network and application keys, so there is no end-to-end encryption against whoever runs it. On your own private network that party is you, so it is usually acceptable.

---

## 5. Multiple Choice
📖 Review: [LNS Overview](../LoRaWAN-Mind_Map/Networks_Servers/LNS_Overview.md)

### LNS-MC-01
**Key:** A F · B T · C T · D T
- **A — False.** The operator provides them.
- **B, C — True.**
- **D — True.** The radio band's rules apply to everyone.

### LNS-MC-02
**Key:** A F · B T · C F · D T
- **A — False.** Several exist, and you must check compatibility.
- **B — True.**
- **C — False.** Payloads are encrypted, but gateways aren't authenticated.
- **D — True.** It keeps the path open from inside.

### LNS-MC-03
**Key:** A T · B T · C F · D T
- **A, B, D — True.** All are server-side rejections.
- **C — False.** Since the gateway receives the frames, the radio side works.
