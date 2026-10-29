# Subject 2 — Self-Test Questions: Radio Fundamentals

*Answers: [RADIO-SelfTest-Answers.md](RADIO-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application, calculations) · 🔴 expert (synthesis, beyond the book) · IDs: RADIO-ST-07 = Radio deck, question 7*

> **Scope.** Book Ch. 2 "Radio transmission and propagation" (§2.1–2.3) and Table 21 (§4.8.4). Short-answer questions take one to three sentences; calculations need no calculator beyond +3 dB ≈ ×2 and +10 dB = ×10. 🔴 ⭐ = beyond the book.

---

## 1. Decibels

**RADIO-ST-01** 🟢 Write the formula of a power ratio in dB. What does its sign tell you? [→ A](RADIO-SelfTest-Answers.md#radio-st-01)

**RADIO-ST-02** 🟢 Give the power ratios corresponding to +10 dB, +3 dB, 0 dB, −3 dB and −10 dB. [→ A](RADIO-SelfTest-Answers.md#radio-st-02)

**RADIO-ST-03** 🟡 Why do radio engineers work in dB rather than with plain power ratios? [→ A](RADIO-SelfTest-Answers.md#radio-st-03)

**RADIO-ST-04** 🟢 What is the dBm, and what power is 0 dBm? [→ A](RADIO-SelfTest-Answers.md#radio-st-04)

**RADIO-ST-05** 🟠 A cable has a gain of −6 dB. What is the ratio $P_R/P_T$, and is it a gain or an attenuation? [→ A](RADIO-SelfTest-Answers.md#radio-st-05)

**RADIO-ST-06** 🟠 Convert 2 W to dBm without a calculator. [→ A](RADIO-SelfTest-Answers.md#radio-st-06)

**RADIO-ST-07** 🟡 Why is "13 dBm + 2 dB" a valid operation while "13 dBm + 10 dBm" is not? What is the total power of a 13 dBm and a 10 dBm signal? [→ A](RADIO-SelfTest-Answers.md#radio-st-07)

---

## 2. Receiving a Signal

**RADIO-ST-08** 🟢 Define RSSI, sensitivity and SNR. [→ A](RADIO-SelfTest-Answers.md#radio-st-08)

**RADIO-ST-09** 🟢 Which two conditions must hold for a signal to be properly received? [→ A](RADIO-SelfTest-Answers.md#radio-st-09)

**RADIO-ST-10** 🟡 A gateway log shows `"rssi": -13, "snr": 9.5` for an uplink. What does it tell you about the device's position? [→ A](RADIO-SelfTest-Answers.md#radio-st-10)

**RADIO-ST-11** 🟡 The received power is below the sensitivity. Which two levers exist, and which one is limited by regulation? [→ A](RADIO-SelfTest-Answers.md#radio-st-11)

**RADIO-ST-24** 🟡 Which receiver is better: one with a sensitivity of −123 dBm or one with −137 dBm? Why? [→ A](RADIO-SelfTest-Answers.md#radio-st-24)

---

## 3. Link Budget and Range

**RADIO-ST-12** 🟢 Define the link budget, and give the typical values for LoRa and for LTE. [→ A](RADIO-SelfTest-Answers.md#radio-st-12)

**RADIO-ST-13** 🟠 A 13 dBm transmitter uses a +2 dB antenna; the air loss is 60 dB; the receiving antenna adds 2 dB and the receiver's sensitivity is −80 dBm. Received power? Received? Link budget? [→ A](RADIO-SelfTest-Answers.md#radio-st-13)

**RADIO-ST-14** 🟢 Write the book's simplified loss formula with its units. [→ A](RADIO-SelfTest-Answers.md#radio-st-14)

**RADIO-ST-15** 🟠 What theoretical distance does a 157 dB link budget give at 868 MHz, and why is that figure unrealistic? [→ A](RADIO-SelfTest-Answers.md#radio-st-15)

**RADIO-ST-16** 🟢 What LoRa distance record does the book report? [→ A](RADIO-SelfTest-Answers.md#radio-st-16)

**RADIO-ST-17** 🟠 In free space, how many dB of extra link budget are needed to double the range? [→ A](RADIO-SelfTest-Answers.md#radio-st-17)

---

## 4. Datasheet and Spreading Factor

**RADIO-ST-18** 🟢 List four features of the SX1262 from its datasheet extract. [→ A](RADIO-SelfTest-Answers.md#radio-st-18)

**RADIO-ST-19** 🟠 Show how the SX1262's 170 dB link budget is obtained, and what it becomes in Europe. [→ A](RADIO-SelfTest-Answers.md#radio-st-19)

**RADIO-ST-20** 🟢 Which minimum SNR can the LoRa demodulator handle at SF7, SF8 and SF12? [→ A](RADIO-SelfTest-Answers.md#radio-st-20)

**RADIO-ST-21** 🟡 What does "SF12 decodes at −20 dB SNR" mean physically? [→ A](RADIO-SelfTest-Answers.md#radio-st-21)

**RADIO-ST-22** 🟡 According to Table 10, what is the price paid for a higher Spreading Factor? [→ A](RADIO-SelfTest-Answers.md#radio-st-22)

**RADIO-ST-23** 🟢 Give the gateway sensitivity at SF7 and at SF12 (125 kHz, Table 21). [→ A](RADIO-SelfTest-Answers.md#radio-st-23)

**RADIO-ST-25** 🔴 ⭐ Derive the SF12 sensitivity at 125 kHz from the thermal noise floor, with a noise figure of 6 dB. [→ A](RADIO-SelfTest-Answers.md#radio-st-25)

**RADIO-ST-26** 🔴 ⭐ The SX1262 datasheet claims −148 dBm while Table 21 gives −137 dBm at SF12. Reconcile the two values. [→ A](RADIO-SelfTest-Answers.md#radio-st-26)

**RADIO-ST-27** 🔴 ⭐ Why is the EU868 power limit quoted sometimes as 14 dBm and sometimes as 16 dBm? [→ A](RADIO-SelfTest-Answers.md#radio-st-27)

---

## 5. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**RADIO-MC-01** 🟡 Which statements about decibels are true?
- **A)** 0 dBm = 1 mW.
- **B)** +3 dB multiplies the power by about 3.
- **C)** −10 dB divides the power by 10.
- **D)** 20 dBm = 100 mW. [→ A](RADIO-SelfTest-Answers.md#radio-mc-01)

**RADIO-MC-02** 🟡 Which statements about reception are true?
- **A)** An RSSI above the sensitivity is enough to receive the signal.
- **B)** In LoRa, a signal with a negative SNR can still be decoded.
- **C)** The sensitivity is the minimum received power the receiver can use.
- **D)** Link budget = PT − RSSI. [→ A](RADIO-SelfTest-Answers.md#radio-mc-02)

**RADIO-MC-03** 🟠 Going from SF7 to SF12 at 125 kHz…
- **A)** lowers the minimum SNR from −7.5 dB to −20 dB.
- **B)** multiplies the chips per symbol by 32.
- **C)** widens the occupied bandwidth.
- **D)** improves the gateway sensitivity by about 14 dB. [→ A](RADIO-SelfTest-Answers.md#radio-mc-03)
