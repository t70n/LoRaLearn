# Subject 7 — Self-Test Questions: Networks, Gateways & LoRaWAN Servers (LNS)

*Answers: [LNS-SelfTest-Answers.md](LNS-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application, decoding) · 🔴 expert (synthesis, beyond the book) · IDs: LNS-ST-07 = LNS deck, question 7*

> **Scope.** Book Ch. 5 (network types, configuration), §6.2 (gateway ↔ Network Server, packet forwarders) and Ch. 9 (your own LoRaWAN server, ChirpStack). 🔴 ⭐ = beyond the book.

---

## 1. Network Types

**LNS-ST-01** 🟢 Name the three LoRaWAN network architectures the book distinguishes. [→ A](LNS-SelfTest-Answers.md#lns-st-01)

**LNS-ST-02** 🟢 In a public operator network, what does the operator manage and what does the user manage? [→ A](LNS-SelfTest-Answers.md#lns-st-02)

**LNS-ST-03** 🟢 Give the five steps of the user journey on a public operator network. [→ A](LNS-SelfTest-Answers.md#lns-st-03)

**LNS-ST-04** 🟢 Name three ways to obtain the LoRaWAN server of a private network, with an example of each. [→ A](LNS-SelfTest-Answers.md#lns-st-04)

**LNS-ST-05** 🟡 What is the drawback of a private network packaged in a single gateway? [→ A](LNS-SelfTest-Answers.md#lns-st-05)

**LNS-ST-06** 🟢 Define a hybrid network. Give two cloud LoRaWAN servers and one free entry tier. [→ A](LNS-SelfTest-Answers.md#lns-st-06)

**LNS-ST-07** 🟡 Using Table 22, compare private and operated networks on costs, skills, coverage and downlink. [→ A](LNS-SelfTest-Answers.md#lns-st-07)

**LNS-ST-08** 🟢 How do you know the coverage of a public network, and of a community network? [→ A](LNS-SelfTest-Answers.md#lns-st-08)

---

## 2. Configuration Steps

**LNS-ST-09** 🟢 List the four configuration steps that apply to any LoRaWAN network. [→ A](LNS-SelfTest-Answers.md#lns-st-09)

**LNS-ST-10** 🟢 Which three elements must be configured in a gateway? [→ A](LNS-SelfTest-Answers.md#lns-st-10)

**LNS-ST-11** 🟡 What simplifies gateway configuration when the packet forwarder comes from the LoRaWAN-server provider? Give the Actility example. [→ A](LNS-SelfTest-Answers.md#lns-st-11)

**LNS-ST-12** 🟢 Which information is entered to register a gateway? [→ A](LNS-SelfTest-Answers.md#lns-st-12)

**LNS-ST-13** 🟡 What is an "application" in a LoRaWAN server? Give two settings applied through it. [→ A](LNS-SelfTest-Answers.md#lns-st-13)

**LNS-ST-14** 🟢 Which information is needed to register any device, whatever its activation mode? [→ A](LNS-SelfTest-Answers.md#lns-st-14)

**LNS-ST-15** 🟡 The manufacturer provided no JoinEUI and no AppKey for your OTAA device. What do you use? [→ A](LNS-SelfTest-Answers.md#lns-st-15)

---

## 3. Packet Forwarders and the Semtech UDP Protocol

**LNS-ST-16** 🟢 What is a packet forwarder, and does the LoRaWAN specification impose one? [→ A](LNS-SelfTest-Answers.md#lns-st-16)

**LNS-ST-17** 🟡 Compare the Semtech UDP Packet Forwarder, LoRa Basics Station and Actility's LRR. [→ A](LNS-SelfTest-Answers.md#lns-st-17)

**LNS-ST-18** 🟢 Describe the format of a PUSH_DATA frame. [→ A](LNS-SelfTest-Answers.md#lns-st-18)

**LNS-ST-19** 🟢 Describe the PUSH_ACK frame. How is it linked to its PUSH_DATA? [→ A](LNS-SelfTest-Answers.md#lns-st-19)

**LNS-ST-20** 🟠 In an `rxpk` JSON object, what do `tmst`, `freq`, `stat`, `datr`, `lsnr`, `rssi`, `size` and `data` mean? [→ A](LNS-SelfTest-Answers.md#lns-st-20)

---

## 4. Your Own Server: Hosting and Docker

**LNS-ST-21** 🟡 Which gateway/server IP placements work without special router configuration, and which one needs static port forwarding? [→ A](LNS-SelfTest-Answers.md#lns-st-21)

**LNS-ST-22** 🟢 Name four possible hosts for your own LoRaWAN server. [→ A](LNS-SelfTest-Answers.md#lns-st-22)

**LNS-ST-23** 🟡 Why install the LoRaWAN server with Docker and Docker Compose? [→ A](LNS-SelfTest-Answers.md#lns-st-23)

---

## 5. ChirpStack

**LNS-ST-24** 🟢 What are ChirpStack's three components, and what does the Gateway Bridge do? [→ A](LNS-SelfTest-Answers.md#lns-st-24)

**LNS-ST-25** 🟠 Which ports do the book's ChirpStack containers expose, and what goes through each one? [→ A](LNS-SelfTest-Answers.md#lns-st-25)

**LNS-ST-26** 🟢 What does the chirpstack-gateway-os-full image contain? [→ A](LNS-SelfTest-Answers.md#lns-st-26)

**LNS-ST-27** 🟡 How does the book's ChirpStack serve EU868 and US915 gateways at the same time? [→ A](LNS-SelfTest-Answers.md#lns-st-27)

**LNS-ST-28** 🔴 ⭐ What changed in ChirpStack v4 compared with the v3 described in the book? [→ A](LNS-SelfTest-Answers.md#lns-st-28)

**LNS-ST-29** 🔴 ⭐ Why is the Semtech UDP protocol insecure, and how does LoRa Basics Station fix it? [→ A](LNS-SelfTest-Answers.md#lns-st-29)

**LNS-ST-30** 🔴 ⭐ How do downlinks work in the Semtech UDP protocol, and why does it work through NAT? [→ A](LNS-SelfTest-Answers.md#lns-st-30)

---

## 6. Scenarios

**LNS-ST-31** 🟠 The first 12 bytes of a captured PUSH_DATA are `02 f9 30 00 b8 27 eb ff fe ae 26 f5`. Identify each field and write the PUSH_ACK the server must return. [→ A](LNS-SelfTest-Answers.md#lns-st-31)

**LNS-ST-32** 🟠 Your ChirpStack runs on a laptop at home behind a router; the gateway is installed at a client site on a 4G modem. No frame ever arrives. Why, and what are two fixes? [→ A](LNS-SelfTest-Answers.md#lns-st-32)

**LNS-ST-33** 🟠 Public, private or hybrid? (a) a start-up with 200 devices across France and no network skills; (b) a factory with 2,000 sensors on one site and a strict data policy; (c) a lab with its own gateways that doesn't want to run servers. [→ A](LNS-SelfTest-Answers.md#lns-st-33)

---

## 7. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**LNS-MC-01** 🟡 Which statements about network types are true?
- **A)** In a public operator network, the user registers its own gateways.
- **B)** A hybrid network combines your own gateways and a cloud-hosted LoRaWAN server.
- **C)** The Things Stack Community Edition is a free cloud entry tier.
- **D)** A private network allows unlimited uplinks within the duty cycle. [→ A](LNS-SelfTest-Answers.md#lns-mc-01)

**LNS-MC-02** 🟡 Which statements about packet forwarders are true?
- **A)** The Semtech UDP Packet Forwarder supports TLS.
- **B)** LoRa Basics Station supports gateway software updates.
- **C)** A PUSH_ACK reuses the token of the PUSH_DATA it acknowledges.
- **D)** The packet-forwarder protocol is imposed by the LoRaWAN specification. [→ A](LNS-SelfTest-Answers.md#lns-mc-02)

**LNS-MC-03** 🟠 Which statements about the book's ChirpStack setup are true?
- **A)** Gateways send UDP to the Gateway Bridge on port 1700.
- **B)** The web interface listens on 8080/tcp.
- **C)** The Gateway Bridge converts packet-forwarder protocols into HTTP.
- **D)** The default credentials are admin / admin. [→ A](LNS-SelfTest-Answers.md#lns-mc-03)
