# Subject 1 — Self-Test Questions: IoT, LPWAN & Medium Sharing

*Answers: [IOT-SelfTest-Answers.md](IOT-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: IOT-ST-07 = short-answer question 7, IOT-MC-02 = multiple choice 2*

> **Scope.** Why low-power wide-area networks exist, how radio bands work, and how many devices can share the same air. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. Why LPWAN Exists

**IOT-ST-01** 🟢 Why can't a battery-powered soil sensor in a remote field simply use Wi-Fi or 4G? [→ A](IOT-SelfTest-Answers.md#iot-st-01)

**IOT-ST-02** 🟢 What trade-off defines a Low Power Wide Area Network (LPWAN)? [→ A](IOT-SelfTest-Answers.md#iot-st-02)

**IOT-ST-03** 🟢 How does the idea of the IoT extend the older idea of Machine-to-Machine communication? [→ A](IOT-SelfTest-Answers.md#iot-st-03)

**IOT-ST-04** 🟢 Four constraints shape almost every IoT end-device. Name them and say why each one matters. [→ A](IOT-SelfTest-Answers.md#iot-st-04)

**IOT-ST-05** 🟡 A chart of wireless technologies by range and bandwidth makes 5G look better than everything else. What is misleading about that picture? [→ A](IOT-SelfTest-Answers.md#iot-st-05)

**IOT-ST-06** 🟡 Cellular LPWANs (NB-IoT, LTE-M) and LoRaWAN both target low-power devices. What is the essential difference in how they are deployed? [→ A](IOT-SelfTest-Answers.md#iot-st-06)

**IOT-ST-07** 🟠 Choose a technology family for each case and justify it: (a) a water meter sending 10 bytes twice a day from a basement for 10 years; (b) a mains-powered security camera; (c) a fitness band that syncs with a phone. [→ A](IOT-SelfTest-Answers.md#iot-st-07)

**IOT-ST-08** 🟠 Someone proposes LoRaWAN for 1,000 video cameras in the countryside "because it has great range". What do you answer? [→ A](IOT-SelfTest-Answers.md#iot-st-08)

---

## 2. Radio Bands

**IOT-ST-09** 🟢 What does it mean that a radio band is licence-free, and what is the catch? [→ A](IOT-SelfTest-Answers.md#iot-st-09)

**IOT-ST-10** 🟡 Why does a "free" band still come with limits on power and transmission time? [→ A](IOT-SelfTest-Answers.md#iot-st-10)

**IOT-ST-11** 🟡 A LoRa radio chip can work at 433 MHz, 868 MHz or 2.4 GHz, yet a European LoRaWAN network runs at 868 MHz. Why the difference? [→ A](IOT-SelfTest-Answers.md#iot-st-11)

**IOT-ST-12** 🟠 Free-space loss grows with the square of the frequency. How many dB does a link save at 868 MHz compared with 2.4 GHz, and why might someone still choose 2.4 GHz? [→ A](IOT-SelfTest-Answers.md#iot-st-12)

---

## 3. Sharing the Medium

**IOT-ST-13** 🟢 Why must wireless devices share the medium, and what happens if two of them transmit on the same frequency at the same time? [→ A](IOT-SelfTest-Answers.md#iot-st-13)

**IOT-ST-14** 🟢 Imagine many people who need to talk in one building. Use that image to explain FDM, TDM and spread spectrum. [→ A](IOT-SelfTest-Answers.md#iot-st-14)

**IOT-ST-15** 🟡 Classic time sharing relies on a schedule. Why doesn't LoRaWAN use one, and what price does it pay? [→ A](IOT-SelfTest-Answers.md#iot-st-15)

**IOT-ST-16** 🟡 In an unsynchronized network, why do shorter transmissions mean fewer collisions? [→ A](IOT-SelfTest-Answers.md#iot-st-16)

**IOT-ST-17** 🟠 Which sharing mode is at work? (a) a device picks 868.3 MHz instead of 868.1 MHz; (b) a device sends one 50 ms frame every 10 minutes; (c) two devices use the same channel at the same instant with different Spreading Factors. [→ A](IOT-SelfTest-Answers.md#iot-st-17)

**IOT-ST-18** 🔴 In pure ALOHA, devices transmit whenever they want, and channel use peaks at about 18 %. What does this imply for scaling a LoRaWAN network? [→ A](IOT-SelfTest-Answers.md#iot-st-18)

**IOT-ST-19** 🔴 Why can't a LoRa channel carry exactly one perfect simultaneous transmission per Spreading Factor? [→ A](IOT-SelfTest-Answers.md#iot-st-19)

---

## 4. Spreading Codes

**IOT-ST-20** 🟢 What does it mean to "spread" a signal with a code? [→ A](IOT-SelfTest-Answers.md#iot-st-20)

**IOT-ST-21** 🟡 Why must the spreading codes of different users be orthogonal? [→ A](IOT-SelfTest-Answers.md#iot-st-21)

**IOT-ST-22** 🟡 Why can't two users share the same spreading code? [→ A](IOT-SelfTest-Answers.md#iot-st-22)

**IOT-ST-23** 🟡 LoRa gets the benefit of spreading without assigning a code to each device. How? [→ A](IOT-SelfTest-Answers.md#iot-st-23)

**IOT-ST-24** 🟠 Show that the codes `1 −1 1 −1` and `1 1 −1 −1` are orthogonal. What do you get if you multiply a code by itself, and why does that matter? [→ A](IOT-SelfTest-Answers.md#iot-st-24)

**IOT-ST-25** 🟠 In one bit period, users 1, 2 and 3 send bits 1, 0 and 1 with codes `1 −1 1 −1`, `1 1 −1 −1` and `1 −1 −1 1` (bit 1 sends the code, bit 0 sends nothing). What does the antenna receive, and what does user 3 decode? [→ A](IOT-SelfTest-Answers.md#iot-st-25)

**IOT-ST-26** 🟠 Same codes as above, but users 1, 2 and 3 now send 0, 1 and 1. What is received, and what does user 1 decode? [→ A](IOT-SelfTest-Answers.md#iot-st-26)

---

## 5. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**IOT-MC-01** 🟢 Which statements describe a typical IoT end-device?
- **A)** It has limited computing power.
- **B)** It needs high bandwidth to work well.
- **C)** It communicates over a wireless link.
- **D)** It has to be cheap enough to deploy in large numbers. [→ A](IOT-SelfTest-Answers.md#iot-mc-01)

**IOT-MC-02** 🟡 Which statements about sharing the medium in LoRa are true?
- **A)** The band is divided into several channels.
- **B)** A shared schedule prevents all collisions.
- **C)** A device may transmit continuously if it has a lot to say.
- **D)** Several devices can transmit on one channel at the same time. [→ A](IOT-SelfTest-Answers.md#iot-mc-02)

**IOT-MC-03** 🟠 Which statements about licence-free bands are true?
- **A)** You don't need permission to transmit in them.
- **B)** Nothing limits your transmit power.
- **C)** You may receive interference from other users.
- **D)** LoRa, as a modulation, is not tied to one single band. [→ A](IOT-SelfTest-Answers.md#iot-mc-03)
