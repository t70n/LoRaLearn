# Subject 6 — Self-Test Questions: The LoRa / LoRaWAN Frame

*Answers: [FRAME-SelfTest-Answers.md](FRAME-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: FRAME-ST-07 = short-answer question 7, FRAME-MC-02 = multiple choice 2*

> **Scope.** How a frame is built, why each layer and field exists, and how to read a real frame by hand. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. Layers

**FRAME-ST-01** 🟢 Why is a LoRaWAN frame built in layers, and what is the job of each layer? [→ A](FRAME-SelfTest-Answers.md#frame-st-01)

**FRAME-ST-02** 🟡 Which layers does each piece of equipment actually work with: gateway, Network Server, Application Server? [→ A](FRAME-SelfTest-Answers.md#frame-st-02)

**FRAME-ST-03** 🟡 Why is overhead so serious on LoRaWAN when nobody worries about it on Wi-Fi? [→ A](FRAME-SelfTest-Answers.md#frame-st-03)

**FRAME-ST-04** 🟠 How many bytes does the PHY payload hold for 10 bytes of user data with 3 bytes of MAC commands in the header? The MAC header takes 1 byte, address 4, control 1, counter 2, port 1, integrity code 4. [→ A](FRAME-SelfTest-Answers.md#frame-st-04)

---

## 2. Application Payload

**FRAME-ST-05** 🟢 LoRaWAN doesn't define the format of your payload. What is the consequence for an application? [→ A](FRAME-SelfTest-Answers.md#frame-st-05)

**FRAME-ST-06** 🟡 Why would you send a temperature as two raw bytes rather than as a JSON text like `{"temp":21.5}`? [→ A](FRAME-SelfTest-Answers.md#frame-st-06)

**FRAME-ST-07** 🟠 Design a compact payload for a sensor sending a temperature from −40 to +85 °C at 0.1 °C resolution, and a battery level from 0 to 100 %. How many bytes do you need? [→ A](FRAME-SelfTest-Answers.md#frame-st-07)

**FRAME-ST-08** 🟡 Firmware updates over LoRaWAN are possible but difficult. Why, and what makes them feasible? [→ A](FRAME-SelfTest-Answers.md#frame-st-08)

**FRAME-ST-09** 🟡 Why is the port field useful when the payload format is up to you? [→ A](FRAME-SelfTest-Answers.md#frame-st-09)

---

## 3. MAC Layer

**FRAME-ST-10** 🟢 Which questions does the MAC header area answer for the receiver? Give the purpose of each main field. [→ A](FRAME-SelfTest-Answers.md#frame-st-10)

**FRAME-ST-11** 🟡 Why can MAC commands fit into the frame header, but only in a limited amount? [→ A](FRAME-SelfTest-Answers.md#frame-st-11)

**FRAME-ST-12** 🟡 What is the difference between the maximum application payload and the maximum MAC payload? [→ A](FRAME-SelfTest-Answers.md#frame-st-12)

**FRAME-ST-13** 🟠 At the slowest data rate the maximum application payload is 51 bytes. You need 48 bytes of data, and the device must also return a 5-byte MAC answer. Does it fit in one frame? [→ A](FRAME-SelfTest-Answers.md#frame-st-13)

---

## 4. Physical Layer

**FRAME-ST-14** 🟢 Why is the LoRa physical frame so simple compared with cellular radio frames? [→ A](FRAME-SelfTest-Answers.md#frame-st-14)

**FRAME-ST-15** 🟢 What is the difference between the CRC and the MIC? Why have both? [→ A](FRAME-SelfTest-Answers.md#frame-st-15)

**FRAME-ST-16** 🟡 Why is the header sent with the strongest coding, regardless of the payload's coding? [→ A](FRAME-SelfTest-Answers.md#frame-st-16)

**FRAME-ST-17** 🔴 Uplinks carry a payload CRC, but downlinks do not, and downlinks use inverted chirps. Give the likely reasoning. [→ A](FRAME-SelfTest-Answers.md#frame-st-17)

---

## 5. Reading Frames by Hand

**FRAME-ST-18** 🟢 Why do gateways send the payload to the server in Base64 rather than in raw bytes or hexadecimal? [→ A](FRAME-SelfTest-Answers.md#frame-st-18)

**FRAME-ST-19** 🟢 Why does a gateway add radio data such as RSSI, SNR and frequency to each frame it forwards? [→ A](FRAME-SelfTest-Answers.md#frame-st-19)

**FRAME-ST-20** 🟠 Encode the two bytes `0x48 0x69` in Base64. (A=0 … Z=25, a=26 … z=51, 0=52 … 9=61; 6 bits per character; complete the last group with zeros; pad with "=" to a multiple of 4.) [→ A](FRAME-SelfTest-Answers.md#frame-st-20)

**FRAME-ST-21** 🟡 In Base64, what is the difference between the zero bits added at the end and the "=" sign? [→ A](FRAME-SelfTest-Answers.md#frame-st-21)

**FRAME-ST-22** 🟠 A PHY payload is `40 D3 1A 01 26 00 07 00 0F D6 86 EE 50 74`. The layout is: message type (1) · address (4) · control (1) · counter (2) · port (1) · payload · MIC (4). Split it into fields. [→ A](FRAME-SelfTest-Answers.md#frame-st-22)

**FRAME-ST-23** 🟠 In that frame, multi-byte fields are little-endian. What are the device address and the counter? What does port 0x0F mean in decimal? [→ A](FRAME-SelfTest-Answers.md#frame-st-23)

**FRAME-ST-24** 🟡 Looking at that frame, which values could anyone on the same channel read, and which not? [→ A](FRAME-SelfTest-Answers.md#frame-st-24)

**FRAME-ST-25** 🟠 A frame's first byte is the message type in its top 3 bits: 000 Join-Request, 001 Join-Accept, 010 unconfirmed up, 011 unconfirmed down, 100 confirmed up, 101 confirmed down. Identify 0x40, 0x80, 0x60 and 0x20. [→ A](FRAME-SelfTest-Answers.md#frame-st-25)

**FRAME-ST-26** 🔴 In an uplink's control byte, bit 7 is ADR, bit 6 ADR-ack request, bit 5 ACK, and bits 3–0 the length of the MAC commands. Decode 0xA0 and 0x83. [→ A](FRAME-SelfTest-Answers.md#frame-st-26)

**FRAME-ST-27** 🔴 You find `03 51 FF 00 01` in a frame's option field. Knowing that 03 announces an ADR command followed by data-rate/power (1 byte), channel mask (2 bytes, little-endian), and redundancy (1 byte), decode it. [→ A](FRAME-SelfTest-Answers.md#frame-st-27)

**FRAME-ST-28** 🔴 Port 0 is reserved, and so are some high port numbers. Why reserve ports at all? [→ A](FRAME-SelfTest-Answers.md#frame-st-28)

---

## 6. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**FRAME-MC-01** 🟡 Which statements about the MAC frame are true?
- **A)** Headers are readable without any key.
- **B)** The integrity code covers the headers too.
- **C)** MAC commands are always present.
- **D)** A frame can be sent with no application payload. [→ A](FRAME-SelfTest-Answers.md#frame-mc-01)

**FRAME-MC-02** 🟡 Which statements about Base64 are true?
- **A)** Each character carries 6 bits.
- **B)** It uses only printable characters.
- **C)** It is more compact than the raw bytes.
- **D)** The output length is a multiple of 4. [→ A](FRAME-SelfTest-Answers.md#frame-mc-02)

**FRAME-MC-03** 🟠 A frame has message type 0x40, counter 7, port 15, and payload `D6`. Which statements are true?
- **A)** It asks for an acknowledgment.
- **B)** Its counter is visible to anyone.
- **C)** The device sent it.
- **D)** The value of the payload can be read without a key. [→ A](FRAME-SelfTest-Answers.md#frame-mc-03)
