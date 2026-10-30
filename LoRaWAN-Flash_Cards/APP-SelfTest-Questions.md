# Subject 8 — Self-Test Questions: Exporting Data & IoT Platforms

*Answers: [APP-SelfTest-Answers.md](APP-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: APP-ST-07 = short-answer question 7, APP-MC-02 = multiple choice 2*

> **Scope.** How data travels from the LoRaWAN server to an application and back, with HTTP and MQTT, and what an IoT platform is made of. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. The Application Side

**APP-ST-01** 🟢 Data has reached the LoRaWAN server. What still has to happen before a user can make use of it? [→ A](APP-SelfTest-Answers.md#app-st-01)

**APP-ST-02** 🟡 Why not simply keep data in the LoRaWAN server and consult it there? [→ A](APP-SelfTest-Answers.md#app-st-02)

**APP-ST-03** 🟡 Why can the methods for exporting data be the same as those used in any other IoT system? [→ A](APP-SelfTest-Answers.md#app-st-03)

---

## 2. HTTP: Pull and Push

**APP-ST-04** 🟢 In HTTP, what distinguishes the client from the server? [→ A](APP-SelfTest-Answers.md#app-st-04)

**APP-ST-05** 🟢 Why is polling a poor way to collect sensor data? [→ A](APP-SelfTest-Answers.md#app-st-05)

**APP-ST-06** 🟢 How does HTTP POST (a webhook) fix polling? What changes in the roles? [→ A](APP-SelfTest-Answers.md#app-st-06)

**APP-ST-07** 🟡 What new requirements come with webhooks? [→ A](APP-SelfTest-Answers.md#app-st-07)

**APP-ST-08** 🟠 A sensor sends 4 uplinks a day at random times, and your application polls every minute. How many requests are made per day, and how many are useful? [→ A](APP-SelfTest-Answers.md#app-st-08)

**APP-ST-09** 🟠 Name the HTTP client and server: (a) a script fetching stored uplinks; (b) the LoRaWAN server sending each uplink to your web service; (c) your dashboard sending a command to the LoRaWAN server. [→ A](APP-SelfTest-Answers.md#app-st-09)

**APP-ST-10** 🟠 You set up a webhook pointing to your laptop's local address, and nothing ever arrives. Why? [→ A](APP-SelfTest-Answers.md#app-st-10)

**APP-ST-11** 🟠 Your HTTP request to send a downlink returned "200 OK", but an hour later the device still hasn't reacted. Is that a bug? [→ A](APP-SelfTest-Answers.md#app-st-11)

**APP-ST-12** 🟡 Why does every request to a LoRaWAN server carry an API key? [→ A](APP-SelfTest-Answers.md#app-st-12)

---

## 3. MQTT

**APP-ST-13** 🟢 How does publish/subscribe differ from request/reply? [→ A](APP-SelfTest-Answers.md#app-st-13)

**APP-ST-14** 🟢 What does a broker do? [→ A](APP-SelfTest-Answers.md#app-st-14)

**APP-ST-15** 🟡 What does it mean that publishers and subscribers are decoupled, and why is that useful? [→ A](APP-SelfTest-Answers.md#app-st-15)

**APP-ST-16** 🟡 Compared with webhooks, what does MQTT make easier for an application running behind a router? [→ A](APP-SelfTest-Answers.md#app-st-16)

**APP-ST-17** 🟡 Why does an MQTT client declare a keep-alive time? [→ A](APP-SelfTest-Answers.md#app-st-17)

**APP-ST-18** 🟠 Given topics `House/Bedroom/Temperature`, `House/Bedroom/Noise`, `House/Kitchen/Temperature` and `House/Garden/Soil/Humidity`: which ones match `House/+/Temperature`, `House/#` and `House/+`? (+ matches exactly one level; # matches all the levels below.) [→ A](APP-SelfTest-Answers.md#app-st-18)

**APP-ST-19** 🟠 You have 500 devices. Would you use one topic per device, or a single topic for all? Why? [→ A](APP-SelfTest-Answers.md#app-st-19)

**APP-ST-20** 🟡 Why shouldn't you use a free public test broker for real data? [→ A](APP-SelfTest-Answers.md#app-st-20)

**APP-ST-21** 🟡 A LoRaWAN server can act as the MQTT broker, or as a client of an external broker. What is the practical difference? [→ A](APP-SelfTest-Answers.md#app-st-21)

---

## 4. Delivery Guarantees

**APP-ST-22** 🟢 In your own words, what do QoS 0, 1 and 2 promise? [→ A](APP-SelfTest-Answers.md#app-st-22)

**APP-ST-23** 🟡 Why can QoS 1 produce duplicates? [→ A](APP-SelfTest-Answers.md#app-st-23)

**APP-ST-24** 🟡 Why not always use QoS 2, as it is the strongest guarantee? [→ A](APP-SelfTest-Answers.md#app-st-24)

**APP-ST-25** 🟡 Choose a QoS: (a) a temperature sent every 5 minutes; (b) a command that opens a gate; (c) a meter index used for billing. [→ A](APP-SelfTest-Answers.md#app-st-25)

**APP-ST-26** 🟠 100 messages at QoS 0, 1 and 2: how many MQTT packets on one hop? Why does it scale so? [→ A](APP-SelfTest-Answers.md#app-st-26)

**APP-ST-27** 🟠 A subscriber (QoS 1, persistent session) goes offline for 10 minutes while 5 messages are published at QoS 0. How many does it get when it reconnects? And if they were published at QoS 1? [→ A](APP-SelfTest-Answers.md#app-st-27)

**APP-ST-28** 🔴 Your MQTT link uses QoS 2 and the uplinks are unconfirmed. Is delivery from sensor to dashboard guaranteed? [→ A](APP-SelfTest-Answers.md#app-st-28)

**APP-ST-29** 🔴 With QoS 1, how would you make a LoRaWAN application safe against duplicate messages? [→ A](APP-SelfTest-Answers.md#app-st-29)

---

## 5. Platforms

**APP-ST-30** 🟢 What are the four functions any IoT platform must provide? [→ A](APP-SelfTest-Answers.md#app-st-30)

**APP-ST-31** 🟡 Buying an IoT platform or building one: what are you really choosing between? [→ A](APP-SelfTest-Answers.md#app-st-31)

**APP-ST-32** 🟡 Why is a time-series database a natural choice for sensor data? [→ A](APP-SelfTest-Answers.md#app-st-32)

**APP-ST-33** 🟠 Propose a minimal open-source chain that receives uplinks over MQTT, stores them and draws graphs. What does each component do? [→ A](APP-SelfTest-Answers.md#app-st-33)

**APP-ST-34** 🔴 Your security policy forbids the network operator from reading payloads. How does that change the application's architecture? [→ A](APP-SelfTest-Answers.md#app-st-34)

**APP-ST-35** 🔴 A dashboard shows no data for three hours from one sensor. Using the whole chain, how do you tell whether the device, the network or the platform is at fault? [→ A](APP-SelfTest-Answers.md#app-st-35)

---

## 6. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**APP-MC-01** 🟡 Which statements are true?
- **A)** With a pull method, the application decides when to ask.
- **B)** With a webhook, the LoRaWAN server is the HTTP client.
- **C)** Polling delivers data the moment it arrives.
- **D)** A webhook receiver must be reachable by the server. [→ A](APP-SelfTest-Answers.md#app-mc-01)

**APP-MC-02** 🟡 Which statements about MQTT are true?
- **A)** A publisher must know its subscribers.
- **B)** A single message can reach several subscribers.
- **C)** An MQTT client needs no public address.
- **D)** The broker is optional. [→ A](APP-SelfTest-Answers.md#app-mc-02)

**APP-MC-03** 🟠 Which statements about reliability are true?
- **A)** QoS 2 needs more packets than QoS 1.
- **B)** QoS 1 can deliver a message twice.
- **C)** Using QoS 2 ensures that no sensor reading is ever lost.
- **D)** A persistent session only helps if messages were published at QoS 1 or above. [→ A](APP-SelfTest-Answers.md#app-mc-03)
