# Subject 7 — Self-Test Questions: Networks, Gateways & LoRaWAN Servers (LNS)

*Answers: [LNS-SelfTest-Answers.md](LNS-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: LNS-ST-07 = short-answer question 7, LNS-MC-02 = multiple choice 2*

> **Scope.** Who runs a LoRaWAN network and why, how devices and gateways get connected, how gateways talk to servers, and what it takes to run your own server. LNS = LoRaWAN Network Server. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. Who Runs the Network?

**LNS-ST-01** 🟢 What separates a public, a private and a hybrid LoRaWAN network? [→ A](LNS-SelfTest-Answers.md#lns-st-01)

**LNS-ST-02** 🟡 When is it worth building a private network rather than paying an operator? [→ A](LNS-SelfTest-Answers.md#lns-st-02)

**LNS-ST-03** 🟢 What makes a hybrid network attractive? [→ A](LNS-SelfTest-Answers.md#lns-st-03)

**LNS-ST-04** 🟡 A LoRaWAN server packaged inside a single gateway is very simple to set up. What do you give up? [→ A](LNS-SelfTest-Answers.md#lns-st-04)

**LNS-ST-05** 🟡 Why do operators usually limit or charge for downlinks while being generous with uplinks? [→ A](LNS-SelfTest-Answers.md#lns-st-05)

**LNS-ST-06** 🟡 Why does roaming between operators need a shared channel plan? [→ A](LNS-SelfTest-Answers.md#lns-st-06)

**LNS-ST-07** 🟠 Public, private or hybrid? (a) a start-up with 200 devices across a country and no network skills; (b) a factory with 2,000 sensors on one site and a strict data policy; (c) a lab with its own gateways that doesn't want to run servers. [→ A](LNS-SelfTest-Answers.md#lns-st-07)

**LNS-ST-08** 🟠 An operator charges €1.5 per device per month. A private network costs €15,000 up front and €2,000 per year. For 1,000 devices, when does private become cheaper? What does this calculation leave out? [→ A](LNS-SelfTest-Answers.md#lns-st-08)

**LNS-ST-09** 🔴 A logistics company tracks containers across several countries, and also monitors its warehouses in detail. Propose a network strategy. [→ A](LNS-SelfTest-Answers.md#lns-st-09)

**LNS-ST-10** 🔴 A community coverage map shows a green dot at your site. Why isn't that proof that your devices will work? [→ A](LNS-SelfTest-Answers.md#lns-st-10)

---

## 2. Getting Connected

**LNS-ST-11** 🟢 What has to be in place before a sensor's data can reach your application? Give the logical order. [→ A](LNS-SelfTest-Answers.md#lns-st-11)

**LNS-ST-12** 🟢 Why does a device have to be registered in advance on the server? [→ A](LNS-SelfTest-Answers.md#lns-st-12)

**LNS-ST-13** 🟢 Why are devices grouped into "applications" on a LoRaWAN server? [→ A](LNS-SelfTest-Answers.md#lns-st-13)

**LNS-ST-14** 🟡 Why does device registration ask for protocol and regional versions? What could go wrong if they are wrong? [→ A](LNS-SelfTest-Answers.md#lns-st-14)

**LNS-ST-15** 🟠 A gateway's log shows a device's Join-Requests, but no Join-Accept ever comes back. What are the likely causes? [→ A](LNS-SelfTest-Answers.md#lns-st-15)

**LNS-ST-16** 🟠 A device transmits, but the gateway's log stays empty. What do you check? [→ A](LNS-SelfTest-Answers.md#lns-st-16)

**LNS-ST-17** 🟠 The gateway sees an ABP device's uplinks and forwards them, but nothing shows up in the application. Where would you look? [→ A](LNS-SelfTest-Answers.md#lns-st-17)

---

## 3. Gateways and Packet Forwarders

**LNS-ST-18** 🟢 What is a packet forwarder, and why does a gateway need one? [→ A](LNS-SelfTest-Answers.md#lns-st-18)

**LNS-ST-19** 🟡 The LoRaWAN standard defines the device–server dialogue, but not the gateway–server link. What is the practical consequence? [→ A](LNS-SelfTest-Answers.md#lns-st-19)

**LNS-ST-20** 🟡 Why is a plain UDP forwarder considered unfit for production, even though LoRaWAN frames are encrypted anyway? [→ A](LNS-SelfTest-Answers.md#lns-st-20)

**LNS-ST-21** 🟡 What does a modern forwarder bring beyond security, and why does that matter for a fleet of gateways? [→ A](LNS-SelfTest-Answers.md#lns-st-21)

**LNS-ST-22** 🟡 A forwarder sends a random token with each message, and the server echoes it in its acknowledgment. Why? [→ A](LNS-SelfTest-Answers.md#lns-st-22)

**LNS-ST-23** 🟠 A gateway message starts `02 f9 30 00 b8 27 eb ff fe ae 26 f5`: version (1 byte), token (2), message type (1, 00 = data), gateway identifier (8). Identify the fields, and write the acknowledgment, which has version, the same token, and type 01. [→ A](LNS-SelfTest-Answers.md#lns-st-23)

**LNS-ST-24** 🟠 A gateway reports: frequency 868.5, data rate SF7BW125, SNR +6.5 dB, RSSI −1 dBm, size 18 bytes, CRC OK. What can you deduce about the device, the link, and the user data (13 bytes of LoRaWAN overhead)? [→ A](LNS-SelfTest-Answers.md#lns-st-24)

**LNS-ST-25** 🔴 Gateways often sit behind a NAT router, yet the server must be able to send them downlinks at any moment. How can this work? [→ A](LNS-SelfTest-Answers.md#lns-st-25)

---

## 4. Running Your Own Server

**LNS-ST-26** 🟡 A gateway behind a home router can reach a cloud server without any configuration. Why doesn't the opposite work? [→ A](LNS-SelfTest-Answers.md#lns-st-26)

**LNS-ST-27** 🟠 Your server runs on a laptop at home, and your gateway is on a 4G modem at a client site. Nothing arrives. Why, and what are two fixes? [→ A](LNS-SelfTest-Answers.md#lns-st-27)

**LNS-ST-28** 🟢 What problem does Docker solve when installing a LoRaWAN server? [→ A](LNS-SelfTest-Answers.md#lns-st-28)

**LNS-ST-29** 🟡 Why would a server put a bridge component between the gateways and the Network Server? [→ A](LNS-SelfTest-Answers.md#lns-st-29)

**LNS-ST-30** 🟠 In a self-hosted setup, gateways send UDP to port 1700 and the web interface is on TCP port 8080. The interface opens fine but the gateway never appears. What do you check? [→ A](LNS-SelfTest-Answers.md#lns-st-30)

**LNS-ST-31** 🔴 A LoRaWAN server can run inside a Raspberry Pi gateway or in the cloud. Compare the two. [→ A](LNS-SelfTest-Answers.md#lns-st-31)

**LNS-ST-32** 🔴 All-in-one servers combine the Network and Application Servers. What property does that give up, and when is it acceptable? [→ A](LNS-SelfTest-Answers.md#lns-st-32)

---

## 5. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**LNS-MC-01** 🟡 Which statements are true?
- **A)** On a public network, the user must install gateways.
- **B)** In a hybrid network, the servers are hosted by a provider.
- **C)** A private network has no subscription fee per device.
- **D)** Even on a private network, regulatory airtime limits apply. [→ A](LNS-SelfTest-Answers.md#lns-mc-01)

**LNS-MC-02** 🟡 Which statements about the gateway–server link are true?
- **A)** The LoRaWAN specification imposes one gateway protocol.
- **B)** A gateway must reach its server over IP.
- **C)** LoRaWAN payload encryption protects a plain UDP gateway link from fake gateways.
- **D)** A gateway behind NAT can receive downlinks. [→ A](LNS-SelfTest-Answers.md#lns-mc-02)

**LNS-MC-03** 🟠 A device's frames reach the gateway but don't appear in the application. Which causes are plausible?
- **A)** The device isn't registered on the server.
- **B)** The device's keys don't match the server's.
- **C)** The frequency plan is wrong.
- **D)** The frame counter restarted after a reset. [→ A](LNS-SelfTest-Answers.md#lns-mc-03)
