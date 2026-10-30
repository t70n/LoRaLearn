# Subject 2 — Self-Test Questions: Radio Fundamentals

*Answers: [RADIO-SelfTest-Answers.md](RADIO-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: RADIO-ST-07 = short-answer question 7, RADIO-MC-02 = multiple choice 2*

> **Scope.** Decibels, what a receiver needs to decode a signal, link budgets and range. Mental calculation rules: +3 dB ≈ ×2 and +10 dB = ×10. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. Thinking in Decibels

**RADIO-ST-01** 🟢 Why do radio engineers work in decibels rather than with plain power ratios? [→ A](RADIO-SelfTest-Answers.md#radio-st-01)

**RADIO-ST-02** 🟢 What is the difference between dB and dBm? [→ A](RADIO-SelfTest-Answers.md#radio-st-02)

**RADIO-ST-03** 🟡 Why is "13 dBm + 2 dB" a valid operation while "13 dBm + 10 dBm" is not? What is the total power of those two signals? [→ A](RADIO-SelfTest-Answers.md#radio-st-03)

**RADIO-ST-04** 🟡 You halve the transmit power of a device. How many dB do you lose, and what happens to the free-space range? [→ A](RADIO-SelfTest-Answers.md#radio-st-04)

**RADIO-ST-05** 🟠 A cable loses 6 dB. What fraction of the power comes out? Work it out without a calculator. [→ A](RADIO-SelfTest-Answers.md#radio-st-05)

**RADIO-ST-06** 🟠 Using only "+3 dB ≈ ×2" and "+10 dB = ×10", express 2 W and 25 mW in dBm. [→ A](RADIO-SelfTest-Answers.md#radio-st-06)

**RADIO-ST-07** 🟠 A gateway antenna delivers −110 dBm. The signal passes a cable with 3 dB of loss, then an amplifier with 20 dB of gain. What power comes out, and why is this calculation so easy? [→ A](RADIO-SelfTest-Answers.md#radio-st-07)

---

## 2. Receiving a Signal

**RADIO-ST-08** 🟢 Explain RSSI, sensitivity and SNR in your own words. [→ A](RADIO-SelfTest-Answers.md#radio-st-08)

**RADIO-ST-09** 🟡 Why isn't "RSSI above the sensitivity" enough to guarantee reception? Give a situation where a strong signal still fails. [→ A](RADIO-SelfTest-Answers.md#radio-st-09)

**RADIO-ST-10** 🟢 What does a negative SNR mean, and why isn't it the end of the story for LoRa? [→ A](RADIO-SelfTest-Answers.md#radio-st-10)

**RADIO-ST-11** 🟡 Which receiver is better: one with a sensitivity of −123 dBm or one with −137 dBm? By how much? [→ A](RADIO-SelfTest-Answers.md#radio-st-11)

**RADIO-ST-12** 🟡 Two uplinks reach a gateway: A with RSSI −13 dBm and SNR +9.5 dB, B with RSSI −118 dBm and SNR −12 dB. What can you say about each device? [→ A](RADIO-SelfTest-Answers.md#radio-st-12)

**RADIO-ST-13** 🟡 Why does a wider receive bandwidth mean more noise? [→ A](RADIO-SelfTest-Answers.md#radio-st-13)

---

## 3. Link Budget and Range

**RADIO-ST-14** 🟢 What is a link budget? Explain it as if it were money. [→ A](RADIO-SelfTest-Answers.md#radio-st-14)

**RADIO-ST-15** 🟡 Regulation caps the transmit power. How can a technology still increase its link budget? [→ A](RADIO-SelfTest-Answers.md#radio-st-15)

**RADIO-ST-16** 🟢 How does free-space loss depend on distance and frequency? [→ A](RADIO-SelfTest-Answers.md#radio-st-16)

**RADIO-ST-17** 🟠 A 13 dBm transmitter uses a +2 dB antenna, the path loses 60 dB, the receiving antenna adds 2 dB, and the receiver's sensitivity is −80 dBm. What power is received? Is the link fine? What is the link budget, ignoring antennas? [→ A](RADIO-SelfTest-Answers.md#radio-st-17)

**RADIO-ST-18** 🟠 In free space, how much extra link budget do you need to double the range? To go ten times farther? [→ A](RADIO-SelfTest-Answers.md#radio-st-18)

**RADIO-ST-19** 🟠 A device transmits at 14 dBm and the gateway's sensitivity is −137 dBm. The device is indoors (20 dB of wall loss) and you keep a 10 dB margin. Using $L=20\log_{10}D+20\log_{10}F+32.44$ (D in km, F in MHz), how far can it be in free space at 868 MHz? [→ A](RADIO-SelfTest-Answers.md#radio-st-19)

**RADIO-ST-20** 🟡 A link budget of 157 dB would mean thousands of kilometres in free space. Why do real ground links reach only a few km to a few tens of km? [→ A](RADIO-SelfTest-Answers.md#radio-st-20)

**RADIO-ST-21** 🟡 Two identical gateways are installed, one on a rooftop and one in a basement. Why does the location matter more than a few dB of transmit power? [→ A](RADIO-SelfTest-Answers.md#radio-st-21)

**RADIO-ST-22** 🔴 Thermal noise is −174 dBm/Hz. For a receiver with 125 kHz bandwidth and a 6 dB noise figure, derive the sensitivity if the demodulator works down to −20 dB SNR. [→ A](RADIO-SelfTest-Answers.md#radio-st-22)

**RADIO-ST-23** 🔴 Narrowing the bandwidth from 125 kHz to 7.8 kHz improves sensitivity by about 12 dB. Why don't LoRaWAN networks simply use such narrow channels? [→ A](RADIO-SelfTest-Answers.md#radio-st-23)

**RADIO-ST-24** 🔴 A European transmit-power limit is quoted sometimes as 14 dBm and sometimes as 16 dBm. How can both be right? [→ A](RADIO-SelfTest-Answers.md#radio-st-24)

---

## 4. Spreading Factor and Robustness

**RADIO-ST-25** 🟢 In one sentence each: what does a higher Spreading Factor give you, and what does it cost? [→ A](RADIO-SelfTest-Answers.md#radio-st-25)

**RADIO-ST-26** 🟡 Why does a longer symbol make a signal easier to detect in noise? [→ A](RADIO-SelfTest-Answers.md#radio-st-26)

**RADIO-ST-27** 🟠 A demodulator needs −7.5 dB SNR at SF7, and each SF step lowers that by 2.5 dB. A device arrives with an SNR of −13 dB. Which Spreading Factors can decode it? [→ A](RADIO-SelfTest-Answers.md#radio-st-27)

**RADIO-ST-28** 🟠 A chip's datasheet advertises a 170 dB link budget with +22 dBm output and −148 dBm sensitivity. Why won't a European LoRaWAN deployment get 170 dB? [→ A](RADIO-SelfTest-Answers.md#radio-st-28)

---

## 5. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**RADIO-MC-01** 🟡 Which statements about decibels are true?
- **A)** 0 dBm is 1 mW.
- **B)** +3 dB multiplies the power by about 3.
- **C)** −10 dB divides the power by 10.
- **D)** 20 dBm is 100 mW. [→ A](RADIO-SelfTest-Answers.md#radio-mc-01)

**RADIO-MC-02** 🟡 Which statements about reception are true?
- **A)** A received power above the sensitivity is always enough.
- **B)** A signal weaker than the noise can still be decoded with LoRa.
- **C)** A more negative sensitivity is better.
- **D)** The link budget compares the transmit power with the received power. [→ A](RADIO-SelfTest-Answers.md#radio-mc-02)

**RADIO-MC-03** 🟠 Going from SF7 to SF12 at a fixed bandwidth…
- **A)** lets the receiver work at a much lower SNR.
- **B)** makes each symbol 32 times longer.
- **C)** widens the occupied bandwidth.
- **D)** improves sensitivity by more than 10 dB. [→ A](RADIO-SelfTest-Answers.md#radio-mc-03)
