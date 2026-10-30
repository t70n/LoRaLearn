# Subject 4 — Self-Test Questions: LoRaWAN Architecture & MAC

*Answers: [WAN-SelfTest-Answers.md](WAN-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: WAN-ST-07 = short-answer question 7, WAN-MC-02 = multiple choice 2*

> **Scope.** How a LoRaWAN network is organized and why: roles, device classes, acknowledgments, network management, data rates and channels. European (EU868) values unless stated. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. LoRa, LoRaWAN and the Standard

**WAN-ST-01** 🟢 Explain the difference between LoRa and LoRaWAN to someone who knows neither. [→ A](WAN-SelfTest-Answers.md#wan-st-01)

**WAN-ST-02** 🟡 Why is the regional information (frequencies, data rates, power limits) kept apart from the core protocol definition? [→ A](WAN-SelfTest-Answers.md#wan-st-02)

**WAN-ST-03** 🟡 A device configured for the US plan is taken to Europe, into a network of European gateways. What happens, and why? [→ A](WAN-SelfTest-Answers.md#wan-st-03)

**WAN-ST-04** 🟡 Why must a device and its server agree on the protocol version? [→ A](WAN-SelfTest-Answers.md#wan-st-04)

---

## 2. Network Architecture

**WAN-ST-05** 🟢 Follow one sensor reading from the device to the user's screen. What does each element do? [→ A](WAN-SelfTest-Answers.md#wan-st-05)

**WAN-ST-06** 🟡 In a mobile phone network, a phone attaches to one cell. Why isn't a LoRaWAN device attached to any gateway? [→ A](WAN-SelfTest-Answers.md#wan-st-06)

**WAN-ST-07** 🟡 Several gateways forward the same uplink. Why is that an advantage, not a waste? [→ A](WAN-SelfTest-Answers.md#wan-st-07)

**WAN-ST-08** 🟡 Why does a gateway have to listen to all channels and all Spreading Factors at the same time? [→ A](WAN-SelfTest-Answers.md#wan-st-08)

**WAN-ST-09** 🟡 Gateways don't hold any keys. What is the benefit? [→ A](WAN-SelfTest-Answers.md#wan-st-09)

**WAN-ST-10** 🟢 Why is LoRaWAN a star network rather than a mesh, in which devices relay each other's traffic? [→ A](WAN-SelfTest-Answers.md#wan-st-10)

**WAN-ST-11** 🟠 One of three gateways covering a site fails. What must be reconfigured on the devices? [→ A](WAN-SelfTest-Answers.md#wan-st-11)

**WAN-ST-12** 🔴 LoRaWAN places most of its intelligence (data-rate decisions, gateway selection, de-duplication) in the Network Server. Why is that the right place? [→ A](WAN-SelfTest-Answers.md#wan-st-12)

---

## 3. Device Classes and Downlink

**WAN-ST-13** 🟢 What trade-off do the device classes A, B and C represent? [→ A](WAN-SelfTest-Answers.md#wan-st-13)

**WAN-ST-14** 🟢 Why does a class A device listen only right after it has transmitted? [→ A](WAN-SelfTest-Answers.md#wan-st-14)

**WAN-ST-15** 🟡 Why does the first receive window use the same channel and SF as the uplink, while the second uses fixed settings? [→ A](WAN-SelfTest-Answers.md#wan-st-15)

**WAN-ST-16** 🟡 Why can no downlink reach a device that has never transmitted, whatever its class? [→ A](WAN-SelfTest-Answers.md#wan-st-16)

**WAN-ST-17** 🟡 Why does class B need beacons from the gateways? [→ A](WAN-SelfTest-Answers.md#wan-st-17)

**WAN-ST-18** 🟡 Why are classes B and C said to extend class A rather than replace it? [→ A](WAN-SelfTest-Answers.md#wan-st-18)

**WAN-ST-19** 🟠 A class A uplink ends at t = 0 on 868.3 MHz at SF10. When, and with which settings, can a downlink arrive (default timing: 1 s and 2 s)? What if it arrives in the first window? [→ A](WAN-SelfTest-Answers.md#wan-st-19)

**WAN-ST-20** 🟠 Choose a class and justify: (a) a battery-powered parking sensor; (b) a mains-powered street-light controller that must react within seconds; (c) a battery-powered valve that must accept a command every 2 minutes. [→ A](WAN-SelfTest-Answers.md#wan-st-20)

**WAN-ST-21** 🟠 A class A device sends one uplink per hour. A user sends it a command just after an uplink. How long might it wait, and how could you shorten that? [→ A](WAN-SelfTest-Answers.md#wan-st-21)

**WAN-ST-22** 🔴 In class B, how does the spacing of the listening slots affect the design? [→ A](WAN-SelfTest-Answers.md#wan-st-22)

---

## 4. Confirmed and Unconfirmed Traffic

**WAN-ST-23** 🟢 What does a confirmed frame give you that an unconfirmed frame doesn't, and at what price? [→ A](WAN-SelfTest-Answers.md#wan-st-23)

**WAN-ST-24** 🟡 Why shouldn't every uplink be confirmed "to be safe"? [→ A](WAN-SelfTest-Answers.md#wan-st-24)

**WAN-ST-25** 🟡 Why is a LoRaWAN acknowledgment a flag in a frame rather than a dedicated message type? [→ A](WAN-SelfTest-Answers.md#wan-st-25)

**WAN-ST-26** 🟡 A device is told "more downlinks are waiting for you". Why does the server say so, and why is the decision left to the device? [→ A](WAN-SelfTest-Answers.md#wan-st-26)

**WAN-ST-27** 🟠 A log shows: uplink 2 (confirmed); downlink 1 (confirmed, ACK set); uplink 3 (confirmed, ACK set); downlink 2 (confirmed, ACK set, no data). What does each ACK confirm? What do you conclude? [→ A](WAN-SelfTest-Answers.md#wan-st-27)

**WAN-ST-28** 🔴 1,000 devices each send a confirmed uplink every 10 minutes through one gateway, and each acknowledgment takes about 150 ms. What fraction of its time does the gateway spend transmitting? Why is that a serious problem? [→ A](WAN-SelfTest-Answers.md#wan-st-28)

---

## 5. Network Management and Adaptive Data Rate

**WAN-ST-29** 🟢 What are MAC commands for, and how do they differ from application data? [→ A](WAN-SelfTest-Answers.md#wan-st-29)

**WAN-ST-30** 🟡 Why should MAC commands stay hidden from the application? [→ A](WAN-SelfTest-Answers.md#wan-st-30)

**WAN-ST-31** 🟡 Why are MAC commands usually carried inside other frames rather than sent on their own? [→ A](WAN-SelfTest-Answers.md#wan-st-31)

**WAN-ST-32** 🟢 What is Adaptive Data Rate trying to achieve? [→ A](WAN-SelfTest-Answers.md#wan-st-32)

**WAN-ST-33** 🟡 Why is ADR decided by the network and not by the device? [→ A](WAN-SelfTest-Answers.md#wan-st-33)

**WAN-ST-34** 🟡 Why does ADR average several frames and keep a safety margin rather than react to each frame? [→ A](WAN-SelfTest-Answers.md#wan-st-34)

**WAN-ST-35** 🟡 Why is ADR a poor fit for a device on a moving vehicle? [→ A](WAN-SelfTest-Answers.md#wan-st-35)

**WAN-ST-36** 🟡 ADR commands need a downlink to travel in. What happens if a device with ADR enabled gets no downlink for a long time, and why does it matter? [→ A](WAN-SelfTest-Answers.md#wan-st-36)

**WAN-ST-37** 🟠 A device at SF12 is received with SNR +5 dB. SF12 needs −20 dB, you keep a 10 dB margin, and each data-rate step uses 3 dB. How many steps can it climb? What should the network do? [→ A](WAN-SelfTest-Answers.md#wan-st-37)

**WAN-ST-38** 🟠 Decode this ADR command: data-rate/power byte `0x51` (high nibble = data rate, low nibble = power index), channel mask `0x00FF`, repetition count 1. Data rate 5 means SF7 at 125 kHz. [→ A](WAN-SelfTest-Answers.md#wan-st-38)

**WAN-ST-39** 🔴 A device that must keep its link above all else: would you favour more repetitions of each uplink, or a lower data rate? Discuss. [→ A](WAN-SelfTest-Answers.md#wan-st-39)

---

## 6. Data Rates, Channels and Power

**WAN-ST-40** 🟢 In LoRaWAN a "higher data rate" number means a lower Spreading Factor. Why is that logical? [→ A](WAN-SelfTest-Answers.md#wan-st-40)

**WAN-ST-41** 🟢 Why do devices transmit on several channels rather than one? [→ A](WAN-SelfTest-Answers.md#wan-st-41)

**WAN-ST-42** 🟡 Why is the maximum payload smaller at high Spreading Factors? [→ A](WAN-SelfTest-Answers.md#wan-st-42)

**WAN-ST-43** 🟡 Why must a gateway be configured with the same channel plan as its network? [→ A](WAN-SelfTest-Answers.md#wan-st-43)

**WAN-ST-44** 🟠 You must send 60 bytes, but the current data rate allows only 51. What are your options, and what does each one cost? [→ A](WAN-SelfTest-Answers.md#wan-st-44)

**WAN-ST-45** 🟠 A device's SNR at the gateway leaves a comfortable margin. Lowering the SF one step halves its airtime but costs 2.5 dB of sensitivity. What is gained for the device and for the network? [→ A](WAN-SelfTest-Answers.md#wan-st-45)

**WAN-ST-46** 🔴 Your device receives downlinks in the second window on network A (which uses SF9 there), but never on network B (which uses SF12), although its uplinks arrive fine. Its keys were hard-coded, with no join. What is the likely cause, and how do you fix it? [→ A](WAN-SelfTest-Answers.md#wan-st-46)

**WAN-ST-47** 🔴 Why would a network put its fallback downlink channel in a sub-band that allows more airtime and more power, rather than on an ordinary channel? [→ A](WAN-SelfTest-Answers.md#wan-st-47)

**WAN-ST-48** 🔴 Explain why downlink is a far scarcer resource than uplink in LoRaWAN. [→ A](WAN-SelfTest-Answers.md#wan-st-48)

---

## 7. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**WAN-MC-01** 🟡 Which statements about class A are true?
- **A)** The device listens briefly after each uplink.
- **B)** The second receive window reuses the uplink's data rate.
- **C)** The server can answer in both windows for one uplink.
- **D)** The device can't receive anything until it has transmitted. [→ A](WAN-SelfTest-Answers.md#wan-mc-01)

**WAN-MC-02** 🟡 Which statements about MAC commands are true?
- **A)** The device can ask the network to check its connectivity.
- **B)** The network can ask a device for its battery level.
- **C)** They are delivered to the application for logging.
- **D)** They can travel inside a data frame. [→ A](WAN-SelfTest-Answers.md#wan-mc-02)

**WAN-MC-03** 🟠 Which statements about ADR are true?
- **A)** The device chooses its own data rate from the signals it hears.
- **B)** A device at the edge of coverage will stay at a low data rate.
- **C)** ADR helps the whole network, not only the device.
- **D)** ADR suits fast-moving devices best. [→ A](WAN-SelfTest-Answers.md#wan-mc-03)

**WAN-MC-04** 🟡 Which statements about the architecture are true?
- **A)** Gateways decrypt payloads before forwarding them.
- **B)** The Network Server removes duplicate frames.
- **C)** A device sends to a chosen gateway.
- **D)** Losing one gateway doesn't require reconfiguring devices. [→ A](WAN-SelfTest-Answers.md#wan-mc-04)
