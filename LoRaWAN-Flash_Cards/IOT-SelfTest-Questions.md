# Subject 1 — Self-Test Questions: IoT, LPWAN & Medium Sharing

*Answers: [IOT-SelfTest-Answers.md](IOT-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application, calculations) · 🔴 expert (synthesis, beyond the book) · IDs: IOT-ST-07 = IoT deck, question 7; IOT-MC-02 = multiple choice 2*

> **Scope.** Book Ch. 1 "Embedded systems and the IoT" (§1.1–1.3). Short-answer questions take one to three sentences. 🔴 questions marked ⭐ go beyond the book. In the multiple-choice section, mark **every** option True or False.

---

## 1. The IoT Device

**IOT-ST-01** 🟢 What is M2M, and how does the IoT relate to it? [→ A](IOT-SelfTest-Answers.md#iot-st-01)

**IOT-ST-02** 🟢 Which four characteristics describe an embedded system used in the IoT, and which fifth feature makes it an IoT device? [→ A](IOT-SelfTest-Answers.md#iot-st-02)

**IOT-ST-03** 🟡 The IoT market grows fast. At which three stages do new players propose new technologies? [→ A](IOT-SelfTest-Answers.md#iot-st-03)

---

## 2. Wireless Protocols and LPWAN

**IOT-ST-04** 🟢 What do the two axes of the classic IoT-protocol chart represent, and which important criterion does the chart hide? [→ A](IOT-SelfTest-Answers.md#iot-st-04)

**IOT-ST-05** 🟡 NFC sits in the bottom-left corner of the chart (short range, low bandwidth). Why is it not "the worst" protocol? [→ A](IOT-SelfTest-Answers.md#iot-st-05)

**IOT-ST-06** 🟢 What does LPWAN stand for, and which four technologies does the book place in this family? [→ A](IOT-SelfTest-Answers.md#iot-st-06)

**IOT-ST-07** 🟡 Which LPWANs does the book call "extremely long range and extremely low power", and how do they differ from NB-IoT and LTE-M? [→ A](IOT-SelfTest-Answers.md#iot-st-07)

**IOT-ST-25** 🟠 A water meter sends 10 bytes twice a day from a basement and must last 10 years on a battery; a security camera streams video. Place each on the range × bandwidth × power chart and choose a protocol family. [→ A](IOT-SelfTest-Answers.md#iot-st-25)

---

## 3. Frequency Bands

**IOT-ST-08** 🟢 Which two properties define a "free" frequency band in Europe? [→ A](IOT-SelfTest-Answers.md#iot-st-08)

**IOT-ST-09** 🟢 List the five free bands of the book's Table 1 with one protocol for each. [→ A](IOT-SelfTest-Answers.md#iot-st-09)

**IOT-ST-10** 🟡 Which bands can LoRa use in Europe, and which one does LoRaWAN use? [→ A](IOT-SelfTest-Answers.md#iot-st-10)

**IOT-ST-11** 🟡 A band is "free". Does that mean a device may transmit as long and as loud as it wants? [→ A](IOT-SelfTest-Answers.md#iot-st-11)

---

## 4. Sharing the Medium

**IOT-ST-12** 🟢 Why must the medium be shared, and what is the first level of sharing between use cases? [→ A](IOT-SelfTest-Answers.md#iot-st-12)

**IOT-ST-13** 🟢 Define FDM, TDM and spread spectrum in one line each. [→ A](IOT-SelfTest-Answers.md#iot-st-13)

**IOT-ST-14** 🟡 Which of the three sharing modes does LoRa use? Give LoRa's form of each one. [→ A](IOT-SelfTest-Answers.md#iot-st-14)

**IOT-ST-15** 🟡 Why can collisions occur in LoRa although devices transmit only intermittently? [→ A](IOT-SelfTest-Answers.md#iot-st-15)

**IOT-ST-16** 🟢 What is "the beauty of LoRa" according to the book, regarding a single channel? [→ A](IOT-SelfTest-Answers.md#iot-st-16)

**IOT-ST-17** 🟢 Which signal structure do most spread-spectrum systems use, and what does LoRa use instead? [→ A](IOT-SelfTest-Answers.md#iot-st-17)

---

## 5. Spreading Codes

**IOT-ST-18** 🟢 Which matrix gives the four spreading codes of §1.3, and which property must the codes have? [→ A](IOT-SelfTest-Answers.md#iot-st-18)

**IOT-ST-19** 🟡 Describe the transmit step and the receive step of code spreading. [→ A](IOT-SelfTest-Answers.md#iot-st-19)

**IOT-ST-20** 🟠 In one block, users 1, 2 and 3 send bits 1, 0, 1 with codes `1 −1 1 −1`, `1 1 −1 −1` and `1 −1 −1 1`. What does the antenna receive, and what does user 3 decode? [→ A](IOT-SelfTest-Answers.md#iot-st-20)

**IOT-ST-21** 🟠 In block 2 of the book's example (user 1 sends 0, users 2 and 3 send 1), compute the received signal and decode it for user 1. [→ A](IOT-SelfTest-Answers.md#iot-st-21)

**IOT-ST-26** 🟠 Finish the book's Table 7: in blocks 3 and 4, users 1, 2, 3 send (1, 0, 0) and then (0, 1, 0). Give the received sums and each user's decoded bits. [→ A](IOT-SelfTest-Answers.md#iot-st-26)

**IOT-ST-22** 🟡 How many "spreading codes" (Spreading Factors) does the SX1261 offer, and how many does LoRaWAN use? [→ A](IOT-SelfTest-Answers.md#iot-st-22)

**IOT-ST-23** 🔴 ⭐ Why is "eight simultaneous transmissions on the same channel" (one per SF) an idealization? [→ A](IOT-SelfTest-Answers.md#iot-st-23)

**IOT-ST-24** 🔴 ⭐ Unsynchronized LoRaWAN uplinks behave like pure ALOHA. What does it imply for network capacity and for the choice of SF? [→ A](IOT-SelfTest-Answers.md#iot-st-24)

---

## 6. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**IOT-MC-01** 🟢 According to the book, which statements about IoT embedded systems are true?
- **A)** They have a low computing power.
- **B)** They are usually mains-powered and need a high bandwidth.
- **C)** They communicate data over a wireless network.
- **D)** Their price is low. [→ A](IOT-SelfTest-Answers.md#iot-mc-01)

**IOT-MC-02** 🟡 Which statements about how LoRa shares the medium are true?
- **A)** LoRa splits the 868 MHz band into several channels.
- **B)** The gateway synchronizes the devices, so no collision can occur.
- **C)** LoRa allows devices to transmit continuously.
- **D)** Several LoRa devices can transmit on the same channel at the same time. [→ A](IOT-SelfTest-Answers.md#iot-mc-02)

**IOT-MC-03** 🟡 Which statements about free (ISM) bands in Europe are true?
- **A)** 868 MHz is used by Sigfox and LoRa.
- **B)** LoRaWAN in Europe uses both 433 MHz and 868 MHz.
- **C)** Using a free band requires no authorization.
- **D)** 2.4 GHz is used by Wi-Fi, Bluetooth, Zigbee and LoRa. [→ A](IOT-SelfTest-Answers.md#iot-mc-03)
