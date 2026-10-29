# Subject 3 — Self-Test Questions: LoRa Modulation (PHY)

*Answers: [LORA-SelfTest-Answers.md](LORA-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application, calculations) · 🔴 expert (synthesis, beyond the book) · IDs: LORA-ST-07 = LoRa deck, question 7*

> **Scope.** Book Ch. 3 "LoRa modulation (physical layer)" (§3.1–3.5). Unless stated: BW 125 kHz, CR 4/5, preamble 8 symbols. 🔴 ⭐ = beyond the book.

---

## 1. Chirps and Symbols

**LORA-ST-01** 🟢 What does "chirp" stand for, and why is LoRa's modulation called CSS? [→ A](LORA-SelfTest-Answers.md#lora-st-01)

**LORA-ST-02** 🟢 Give the start and end frequencies of a chirp on channel $F_{ch}$ with bandwidth BW. [→ A](LORA-SelfTest-Answers.md#lora-st-02)

**LORA-ST-03** 🟠 Channel 868.1 MHz, bandwidth 125 kHz: what are the chirp's start and end frequencies? [→ A](LORA-SelfTest-Answers.md#lora-st-03)

**LORA-ST-04** 🟢 How many bits does one LoRa symbol carry, and how many different symbols exist? [→ A](LORA-SelfTest-Answers.md#lora-st-04)

**LORA-ST-05** 🟡 What distinguishes two LoRa symbols from each other? [→ A](LORA-SelfTest-Answers.md#lora-st-05)

**LORA-ST-06** 🟠 At SF10, how many different symbols exist, and how is the bit stream `0101110001 1001000110 …` transmitted? [→ A](LORA-SelfTest-Answers.md#lora-st-06)

**LORA-ST-07** 🟠 In the theoretical SF2 example (868.1 MHz, 125 kHz), what are the start frequencies of the four symbols? [→ A](LORA-SelfTest-Answers.md#lora-st-07)

---

## 2. Symbol Time and Bit Rate

**LORA-ST-08** 🟢 Write the formula of $T_{symbol}$ and give its value at SF7 and SF12 (125 kHz). [→ A](LORA-SelfTest-Answers.md#lora-st-08)

**LORA-ST-09** 🟡 What happens to $T_{symbol}$ when SF increases by 1? When the bandwidth doubles? [→ A](LORA-SelfTest-Answers.md#lora-st-09)

**LORA-ST-10** 🟢 Write the LoRa bit-rate formula and give its value for SF7 and SF12 at 125 kHz. [→ A](LORA-SelfTest-Answers.md#lora-st-10)

**LORA-ST-11** 🟡 An SF12 symbol carries more bits than an SF7 symbol, yet SF12 is much slower. Why? [→ A](LORA-SelfTest-Answers.md#lora-st-11)

---

## 3. Coding Rate and Time on Air

**LORA-ST-12** 🟢 What is the coding rate, and what are the overhead ratios of CR 4/5 and CR 4/8? [→ A](LORA-SelfTest-Answers.md#lora-st-12)

**LORA-ST-13** 🟠 Compute the bit rate at SF7 and at SF12 (125 kHz) with CR 4/5. [→ A](LORA-SelfTest-Answers.md#lora-st-13)

**LORA-ST-14** 🟢 What is the LoRa modem calculator, and which outputs does it give? [→ A](LORA-SelfTest-Answers.md#lora-st-14)

**LORA-ST-15** 🟢 Which parts make up a LoRa frame, and what is its Time on Air? [→ A](LORA-SelfTest-Answers.md#lora-st-15)

**LORA-ST-16** 🟡 In the $n_{symbol}$ formula, what do H, DE and CR stand for, and which values do they take for a standard LoRaWAN frame at SF7? [→ A](LORA-SelfTest-Answers.md#lora-st-16)

**LORA-ST-17** 🟠 Show with the formula that a 14-byte PHY payload at SF7 lasts 46.3 ms. [→ A](LORA-SelfTest-Answers.md#lora-st-17)

**LORA-ST-18** 🟠 Give the Time on Air of a 1-byte PHY payload at SF7 and at SF12, and the resulting payload bit rates. [→ A](LORA-SelfTest-Answers.md#lora-st-18)

**LORA-ST-19** 🟢 How many bytes does LoRaWAN typically add around the user data, and what PHY payload size carries one byte of temperature? [→ A](LORA-SelfTest-Answers.md#lora-st-19)

**LORA-ST-20** 🟠 One byte of user data in LoRaWAN: what are the Time on Air and the user bit rate at SF7 and at SF12? [→ A](LORA-SelfTest-Answers.md#lora-st-20)

---

## 4. Duty Cycle and Fair Use

**LORA-ST-21** 🟢 State the EU868 duty-cycle rule. How long must an SF7 device stay silent after a 46.3 ms frame? [→ A](LORA-SelfTest-Answers.md#lora-st-21)

**LORA-ST-22** 🟠 What are the average user bit rates at SF7 and SF12 once the 1 % duty cycle is applied? [→ A](LORA-SelfTest-Answers.md#lora-st-22)

**LORA-ST-23** 🟡 A device has just transmitted on 867.1 MHz. May it immediately transmit on 868.1 MHz? Why? [→ A](LORA-SelfTest-Answers.md#lora-st-23)

**LORA-ST-24** 🟢 What is The Things Network's fair-use policy? [→ A](LORA-SelfTest-Answers.md#lora-st-24)

**LORA-ST-25** 🟠 How many 14-byte uplinks per day does TTN's fair-use policy allow at SF7 and at SF12? [→ A](LORA-SelfTest-Answers.md#lora-st-25)

---

## 5. Inside the Modem and Energy

**LORA-ST-26** 🟢 Describe the LoRa modulator's block diagram. [→ A](LORA-SelfTest-Answers.md#lora-st-26)

**LORA-ST-27** 🟡 Explain the three steps of LoRa demodulation. [→ A](LORA-SelfTest-Answers.md#lora-st-27)

**LORA-ST-28** 🟢 In the book's SDR capture of a real LoRa frame, what comes before the payload chirps? [→ A](LORA-SelfTest-Answers.md#lora-st-28)

**LORA-ST-29** 🟢 List the factors that determine the energy consumption of a LoRa device, according to the book. [→ A](LORA-SelfTest-Answers.md#lora-st-29)

**LORA-ST-30** 🟡 Which two transmission parameters dominate consumption, and what is the catch when reducing each? [→ A](LORA-SelfTest-Answers.md#lora-st-30)

**LORA-ST-31** 🔴 ⭐ The Regional Parameters give 250 bps for DR0, but the book's formula gives 293 bps. Explain the difference. [→ A](LORA-SelfTest-Answers.md#lora-st-31)

**LORA-ST-32** 🔴 ⭐ Why must DE = 1 be used at SF11 and SF12 (125 kHz), and how does it change the ToA formula? [→ A](LORA-SelfTest-Answers.md#lora-st-32)

**LORA-ST-33** 🔴 ⭐ What are the two up-chirps after the preamble used for, and why are downlinks sent with inverted chirps? [→ A](LORA-SelfTest-Answers.md#lora-st-33)

**LORA-ST-34** 🔴 ⭐ ETSI evaluates the duty cycle over one hour. How many 14-byte SF12 uplinks per hour can a device send on one sub-band, and how could it send more? [→ A](LORA-SelfTest-Answers.md#lora-st-34)

---

## 6. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**LORA-MC-01** 🟡 Which statements about chirps and symbols are true?
- **A)** Increasing the SF widens the occupied bandwidth.
- **B)** SF + 1 doubles the symbol time.
- **C)** Doubling the bandwidth doubles the bit rate.
- **D)** The value of a symbol is encoded in the chirp's starting frequency. [→ A](LORA-SelfTest-Answers.md#lora-mc-01)

**LORA-MC-02** 🟠 For a 14-byte PHY payload (125 kHz, CR 4/5):
- **A)** the Time on Air at SF7 is about 46.3 ms.
- **B)** the Time on Air at SF12 is about 1.155 s.
- **C)** the preamble lasts 8 symbols in total.
- **D)** going from SF12 to SF7 divides the Time on Air by about 25. [→ A](LORA-SelfTest-Answers.md#lora-mc-02)

**LORA-MC-03** 🟡 Which statements about the duty cycle and fair use are true?
- **A)** In EU868 the 1 % rule applies per sub-band.
- **B)** After a 1 s frame, a device must stay silent for 99 s.
- **C)** TTN limits each device to 30 uplink messages per day.
- **D)** A private network is not bound by TTN's fair-use policy. [→ A](LORA-SelfTest-Answers.md#lora-mc-03)

**LORA-MC-04** 🟡 Which statements about the coding rate are true?
- **A)** CR 4/8 doubles the number of transmitted bits.
- **B)** In the ToA formula, CR takes the values 1 to 4.
- **C)** A higher CR lowers the SNR threshold in the same way as a higher SF.
- **D)** With CR 4/5, SF12 at 125 kHz gives about 293 bps. [→ A](LORA-SelfTest-Answers.md#lora-mc-04)
