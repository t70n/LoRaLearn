# Subject 8 — Self-Test Questions: Exporting Data & IoT Platforms

*Answers: [APP-SelfTest-Answers.md](APP-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application) · 🔴 expert (synthesis, beyond the book) · IDs: APP-ST-07 = APP deck, question 7*

> **Scope.** Book Ch. 7 "Exporting data from the LoRaWAN server" (§7.1–7.6) and Ch. 10 "Setting up your own user application – IoT platform". 🔴 ⭐ = beyond the book.

---

## 1. The IoT Platform

**APP-ST-01** 🟢 What are the four uplink roles and the four downlink roles of an IoT platform? [→ A](APP-SelfTest-Answers.md#app-st-01)

**APP-ST-02** 🟡 Why does the book say that Chapter 7 is independent of LoRaWAN? [→ A](APP-SelfTest-Answers.md#app-st-02)

**APP-ST-03** 🟡 With end-to-end security, what does the IoT platform become? [→ A](APP-SelfTest-Answers.md#app-st-03)

---

## 2. HTTP GET and POST

**APP-ST-04** 🟢 State the client–server principle. [→ A](APP-SelfTest-Answers.md#app-st-04)

**APP-ST-05** 🟢 With HTTP GET for uplink data, who is the client and who is the server? [→ A](APP-SelfTest-Answers.md#app-st-05)

**APP-ST-06** 🟢 What does a client need in order to send an HTTP GET request to a LoRaWAN server? [→ A](APP-SelfTest-Answers.md#app-st-06)

**APP-ST-07** 🟢 Which TTN feature serves uplinks over HTTP GET, and which tool plays the client in the book? [→ A](APP-SelfTest-Answers.md#app-st-07)

**APP-ST-08** 🟡 Give the two drawbacks of HTTP GET for LoRaWAN data. [→ A](APP-SelfTest-Answers.md#app-st-08)

**APP-ST-09** 🟢 With HTTP POST, who is the client for uplinks, and who is the client for downlinks? [→ A](APP-SelfTest-Answers.md#app-st-09)

**APP-ST-10** 🟢 What does the reply to an uplink HTTP POST contain? [→ A](APP-SelfTest-Answers.md#app-st-10)

**APP-ST-11** 🟠 Describe how to receive LORIOT uplinks with HTTP POST: what do you set up as server, and what as client? [→ A](APP-SelfTest-Answers.md#app-st-11)

**APP-ST-12** 🟠 Which fields does the body of LORIOT's downlink POST request contain? [→ A](APP-SelfTest-Answers.md#app-st-12)

---

## 3. MQTT Basics

**APP-ST-13** 🟢 Which model does MQTT use instead of request/reply, and what is the broker? [→ A](APP-SelfTest-Answers.md#app-st-13)

**APP-ST-14** 🟢 Over which transport and port does unencrypted MQTT run? [→ A](APP-SelfTest-Answers.md#app-st-14)

**APP-ST-15** 🟡 Give the two decoupling properties of MQTT publishers and subscribers. [→ A](APP-SelfTest-Answers.md#app-st-15)

**APP-ST-16** 🟢 What are keepAlive and cleanSession? [→ A](APP-SelfTest-Answers.md#app-st-16)

**APP-ST-21** 🟢 What is an MQTT topic, and what do the wildcards + and # do? [→ A](APP-SelfTest-Answers.md#app-st-21)

**APP-ST-22** 🟠 Which of `House/Bedroom/Temperature`, `House/Bedroom/Noise` and `House/Living Room/Temperature` match `House/+/Temperature`? And `House/#`? [→ A](APP-SelfTest-Answers.md#app-st-22)

**APP-ST-23** 🟢 Which broker and which client does the book use for a first MQTT test, with which settings? [→ A](APP-SelfTest-Answers.md#app-st-23)

---

## 4. QoS and Sessions

**APP-ST-17** 🟢 Define QoS 0, 1 and 2 with their names. [→ A](APP-SelfTest-Answers.md#app-st-17)

**APP-ST-18** 🟡 Why can QoS 1 deliver duplicates, and how does QoS 2 avoid them? [→ A](APP-SelfTest-Answers.md#app-st-18)

**APP-ST-19** 🟢 How many frames do QoS 0, 1 and 2 use? [→ A](APP-SelfTest-Answers.md#app-st-19)

**APP-ST-20** 🟠 According to Table 26, when are messages retransmitted after a client reconnects? [→ A](APP-SelfTest-Answers.md#app-st-20)

---

## 5. MQTT with a LoRaWAN Server

**APP-ST-24** 🟡 Compare "the LoRaWAN server is the broker" with "the LoRaWAN server is an MQTT client". [→ A](APP-SelfTest-Answers.md#app-st-24)

**APP-ST-25** 🟠 Give the Actility + HiveMQ settings of the book's example. [→ A](APP-SelfTest-Answers.md#app-st-25)

---

## 6. Platforms

**APP-ST-26** 🟢 Which three problems does a commercial IoT platform such as CommonSense address? [→ A](APP-SelfTest-Answers.md#app-st-26)

**APP-ST-27** 🟢 Give the four functions of a home-made IoT platform (Table 30). [→ A](APP-SelfTest-Answers.md#app-st-27)

**APP-ST-28** 🟢 What does each component of the TICK stack do, and what does Grafana add? [→ A](APP-SelfTest-Answers.md#app-st-28)

**APP-ST-29** 🟠 Which ports do InfluxDB, Grafana and Chronograf use in the book's Docker setup, and how do the containers find each other? [→ A](APP-SelfTest-Answers.md#app-st-29)

**APP-ST-30** 🔴 ⭐ Which MQTT topics do The Things Stack v3 and ChirpStack v4 use for uplinks and downlinks? [→ A](APP-SelfTest-Answers.md#app-st-30)

**APP-ST-31** 🔴 ⭐ What replaced cleanSession in MQTT 5, and on which port does MQTT over TLS usually run? [→ A](APP-SelfTest-Answers.md#app-st-31)

**APP-ST-32** 🔴 ⭐ Why is "QoS 1 + idempotent processing" a common choice for LoRaWAN uplinks, and which key de-duplicates them? [→ A](APP-SelfTest-Answers.md#app-st-32)

---

## 7. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**APP-MC-01** 🟡 Which statements about HTTP integrations are true?
- **A)** With HTTP GET, the LoRaWAN server pushes the data to the application.
- **B)** With an HTTP POST uplink, the LoRaWAN server is the HTTP client.
- **C)** Polling with GET may return many empty responses.
- **D)** Every LoRaWAN server implements the GET downlink. [→ A](APP-SelfTest-Answers.md#app-mc-01)

**APP-MC-02** 🟡 Which statements about MQTT are true?
- **A)** Publishers and subscribers must run at the same time.
- **B)** # must be the last character of a subscription.
- **C)** + replaces exactly one level.
- **D)** MQTT runs over UDP. [→ A](APP-SelfTest-Answers.md#app-mc-02)

**APP-MC-03** 🟠 Which statements about QoS and sessions are true?
- **A)** QoS 2 uses four frames.
- **B)** cleanSession = True keeps undelivered messages for the next connection.
- **C)** QoS 1 guarantees exactly-once delivery.
- **D)** Persistence needs QoS ≥ 1 on both the publisher and the subscriber. [→ A](APP-SelfTest-Answers.md#app-mc-03)
