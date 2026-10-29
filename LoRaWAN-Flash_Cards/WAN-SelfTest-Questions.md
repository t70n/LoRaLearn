# Subject 4 — Self-Test Questions: LoRaWAN Architecture & MAC

*Answers: [WAN-SelfTest-Answers.md](WAN-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application, calculations) · 🔴 expert (synthesis, beyond the book) · IDs: WAN-ST-07 = WAN deck, question 7*

> **Scope.** Book Ch. 4 "The LoRaWAN protocol", §4.1–4.3 and §4.6–4.8 (security and activation are in the SEC deck). EU868 unless stated. 🔴 ⭐ = beyond the book.

---

## 1. The Standard and Its Documents

**WAN-ST-01** 🟢 What is the LoRa Alliance, and when was it founded? [→ A](WAN-SelfTest-Answers.md#wan-st-01)

**WAN-ST-02** 🟢 List the LoRaWAN versions with their dates. [→ A](WAN-SelfTest-Answers.md#wan-st-02)

**WAN-ST-03** 🟡 Which version moved the physical layer into the Regional Parameters, and which version is "the last 1.0.x"? [→ A](WAN-SelfTest-Answers.md#wan-st-03)

**WAN-ST-04** 🟡 What did LoRaWAN 1.1 bring, and why does the book focus on 1.0.x? [→ A](WAN-SelfTest-Answers.md#wan-st-04)

**WAN-ST-05** 🟢 What does the LoRaWAN specification contain, and what do the Regional Parameters contain? [→ A](WAN-SelfTest-Answers.md#wan-st-05)

**WAN-ST-06** 🟡 Why are the Regional Parameters a separate document? [→ A](WAN-SelfTest-Answers.md#wan-st-06)

**WAN-ST-07** 🟢 Distinguish LoRa from LoRaWAN. [→ A](WAN-SelfTest-Answers.md#wan-st-07)

---

## 2. Network Architecture

**WAN-ST-08** 🟢 Name the elements of the LoRaWAN architecture, from the device to the user. [→ A](WAN-SelfTest-Answers.md#wan-st-08)

**WAN-ST-09** 🟡 Is a LoRaWAN device attached to one gateway? What happens to its uplink? [→ A](WAN-SelfTest-Answers.md#wan-st-09)

**WAN-ST-10** 🟢 What does a LoRaWAN gateway do, and how is it identified? [→ A](WAN-SelfTest-Answers.md#wan-st-10)

**WAN-ST-11** 🟢 What are the two jobs of the Network Server described in §4.2.3? [→ A](WAN-SelfTest-Answers.md#wan-st-11)

**WAN-ST-12** 🟡 What is the book's "LoRaWAN server", and is it an official LoRa Alliance term? [→ A](WAN-SelfTest-Answers.md#wan-st-12)

**WAN-ST-13** 🟢 What are the three main assets of an IoT platform? [→ A](WAN-SelfTest-Answers.md#wan-st-13)

---

## 3. Device Classes and Downlink

**WAN-ST-14** 🟢 Describe class A's receive windows: their timing and radio parameters. [→ A](WAN-SelfTest-Answers.md#wan-st-14)

**WAN-ST-15** 🟡 Can the server answer in both RX1 and RX2 after the same uplink? What happens to RX2 if a frame for the device arrives in RX1? [→ A](WAN-SelfTest-Answers.md#wan-st-15)

**WAN-ST-16** 🟢 What makes class B different from class A, and since which version is it fully specified? [→ A](WAN-SelfTest-Answers.md#wan-st-16)

**WAN-ST-17** 🟢 Describe class C. [→ A](WAN-SelfTest-Answers.md#wan-st-17)

**WAN-ST-18** 🟡 Why are classes B and C called extensions of class A, and in which class does every device join the network? [→ A](WAN-SelfTest-Answers.md#wan-st-18)

**WAN-ST-19** 🟡 Which gateway transmits a downlink? Can a downlink reach a device that has never transmitted? [→ A](WAN-SelfTest-Answers.md#wan-st-19)

---

## 4. Frame Types

**WAN-ST-20** 🟢 Name the four data-frame MTypes. [→ A](WAN-SelfTest-Answers.md#wan-st-20)

**WAN-ST-21** 🟡 How is a confirmed uplink acknowledged, and how is a confirmed downlink acknowledged? [→ A](WAN-SelfTest-Answers.md#wan-st-21)

**WAN-ST-22** 🟡 What is the FPending flag, and who decides what to do with it? [→ A](WAN-SelfTest-Answers.md#wan-st-22)

**WAN-ST-23** 🟠 A class A device sends uplink FCnt = 1; right after, the user schedules an unconfirmed downlink. When is it transmitted? [→ A](WAN-SelfTest-Answers.md#wan-st-23)

**WAN-ST-24** 🟡 Why should a LoRaWAN application limit downlinks and acknowledgments? [→ A](WAN-SelfTest-Answers.md#wan-st-24)

---

## 5. MAC Commands

**WAN-ST-25** 🟢 What are MAC commands, who exchanges them, and who must never see them? [→ A](WAN-SelfTest-Answers.md#wan-st-25)

**WAN-ST-26** 🟢 Give the purpose of LinkCheckReq, LinkADRReq, DevStatusReq and DeviceTimeReq, and say who sends each. [→ A](WAN-SelfTest-Answers.md#wan-st-26)

---

## 6. Data Rate, ADR, Channels and Power

**WAN-ST-27** 🟢 Give the EU868 data-rate table DR0–DR6. [→ A](WAN-SelfTest-Answers.md#wan-st-27)

**WAN-ST-28** 🟡 Who computes ADR, from which measurements, and is the algorithm standardized? [→ A](WAN-SelfTest-Answers.md#wan-st-28)

**WAN-ST-29** 🟠 Decode the book's captured LinkADRReq — DataRate_TXPower 0x51, ChMask 0x00FF, NbTrans 1 — and its LinkADRAns Status 0x07. [→ A](WAN-SelfTest-Answers.md#wan-st-29)

**WAN-ST-30** 🟡 Why does ADR need the ADRAckReq bit, and what does a device do if the network stays silent? [→ A](WAN-SelfTest-Answers.md#wan-st-30)

**WAN-ST-31** 🟢 What is NbTrans? [→ A](WAN-SelfTest-Answers.md#wan-st-31)

**WAN-ST-32** 🟢 Which three channels must every EU868 device know, and which channels do networks such as TTN add? [→ A](WAN-SelfTest-Answers.md#wan-st-32)

**WAN-ST-33** 🟡 How does an OTAA device learn the extra channels? And an ABP device? [→ A](WAN-SelfTest-Answers.md#wan-st-33)

**WAN-ST-34** 🟢 Which channels does the LoRa Alliance recommend sharing for roaming? [→ A](WAN-SelfTest-Answers.md#wan-st-34)

**WAN-ST-35** 🟠 Lowering SF from 12 to 7: what happens to the Time on Air of a 14-byte frame and to the gateway's sensitivity? [→ A](WAN-SelfTest-Answers.md#wan-st-35)

**WAN-ST-36** 🔴 ⭐ Give the class B timing: beacon period, ping-slot periodicity, and the EU868 beacon frequency and DR. [→ A](WAN-SelfTest-Answers.md#wan-st-36)

**WAN-ST-37** 🔴 ⭐ What is the EU868 default RX2 data rate in the Regional Parameters, what does TTN use, and how does an OTAA device learn it? [→ A](WAN-SelfTest-Answers.md#wan-st-37)

**WAN-ST-38** 🔴 ⭐ Describe the device-side ADR back-off with ADR_ACK_LIMIT and ADR_ACK_DELAY. [→ A](WAN-SelfTest-Answers.md#wan-st-38)

**WAN-ST-39** 🔴 ⭐ Give two physical reasons why downlinks are scarce at the gateway level. [→ A](WAN-SelfTest-Answers.md#wan-st-39)

---

## 7. Scenarios

**WAN-ST-40** 🟠 A class A uplink on 868.3 MHz at SF10 ends at t = 0 (EU868 defaults). When, and with which radio parameters, are RX1 and RX2 opened? [→ A](WAN-SelfTest-Answers.md#wan-st-40)

**WAN-ST-41** 🟠 Choose a class for (a) a battery-powered parking sensor, (b) a mains-powered street-light controller that must react within seconds, (c) a battery-powered valve that must accept a command every 2 minutes. [→ A](WAN-SelfTest-Answers.md#wan-st-41)

**WAN-ST-42** 🟠 Logs: `FCnt=2 ConfirmedDataUp` · `NFCnt=1 ConfirmedDataDown, ACK` · `FCnt=3 ConfirmedDataUp, ACK` · `NFCnt=2 ConfirmedDataDown, ACK, no data`. What does each ACK confirm, and what lesson do you draw? [→ A](WAN-SelfTest-Answers.md#wan-st-42)

**WAN-ST-43** 🟠 At DR0 you need to send a 60-byte application payload. Is it possible? What are your options? [→ A](WAN-SelfTest-Answers.md#wan-st-43)

---

## 8. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**WAN-MC-01** 🟡 Which statements about class A are true?
- **A)** RX1 opens 1 s after the end of the uplink.
- **B)** RX2 uses the same SF as the uplink.
- **C)** RX1 and RX2 can both carry a downlink for the same uplink.
- **D)** A class A device cannot receive without first transmitting. [→ A](WAN-SelfTest-Answers.md#wan-mc-01)

**WAN-MC-02** 🟡 Which statements about MAC commands are true?
- **A)** LinkCheckReq is sent by the device.
- **B)** DevStatusAns returns the battery level and the radio status.
- **C)** The Application Server receives MAC commands so that it can log them.
- **D)** LinkADRReq can be piggybacked in a downlink. [→ A](WAN-SelfTest-Answers.md#wan-mc-02)

**WAN-MC-03** 🟠 Which statements about ADR are true?
- **A)** The device decides its new SF.
- **B)** DR5 corresponds to SF7 at 125 kHz.
- **C)** The ADR algorithm is defined in the LoRaWAN specification.
- **D)** The ADRAckReq bit asks the network to answer. [→ A](WAN-SelfTest-Answers.md#wan-mc-03)

**WAN-MC-04** 🟡 Which statements about the architecture are true?
- **A)** Gateways decrypt the payload before forwarding it.
- **B)** The Network Server removes duplicate frames.
- **C)** A gateway is identified by a 64-bit EUI.
- **D)** The IoT platform is defined by the LoRaWAN specification. [→ A](WAN-SelfTest-Answers.md#wan-mc-04)
