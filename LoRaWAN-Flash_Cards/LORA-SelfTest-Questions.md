# Subject 3 — Self-Test Questions: LoRa Modulation (PHY)

*Answers: [LORA-SelfTest-Answers.md](LORA-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: LORA-ST-07 = short-answer question 7, LORA-MC-02 = multiple choice 2*

> **Scope.** How chirps carry data, what sets the speed of a link, why airtime is the key quantity, and how the modem and the battery are affected. Unless stated: 125 kHz bandwidth, coding rate 4/5. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. Chirps and Symbols

**LORA-ST-01** 🟢 What is a chirp, and how does it use the channel? [→ A](LORA-SelfTest-Answers.md#lora-st-01)

**LORA-ST-02** 🟢 A chirp always sweeps the same band. So how can it carry information? [→ A](LORA-SelfTest-Answers.md#lora-st-02)

**LORA-ST-03** 🟡 Why is a chirp more robust against a narrow-band interferer than a single fixed tone? [→ A](LORA-SelfTest-Answers.md#lora-st-03)

**LORA-ST-04** 🟡 When the Spreading Factor rises by one, what happens to a chirp's bandwidth, duration and sweep speed? [→ A](LORA-SelfTest-Answers.md#lora-st-04)

**LORA-ST-05** 🟡 Why does a symbol at Spreading Factor SF have exactly $2^{SF}$ possible values? [→ A](LORA-SelfTest-Answers.md#lora-st-05)

**LORA-ST-06** 🟠 On channel 868.1 MHz with 125 kHz of bandwidth, between which frequencies does a chirp sweep? [→ A](LORA-SelfTest-Answers.md#lora-st-06)

**LORA-ST-07** 🟠 Imagine a toy SF2 modulation on 868.1 MHz with 125 kHz of bandwidth. What are the four possible starting frequencies? [→ A](LORA-SelfTest-Answers.md#lora-st-07)

---

## 2. Speed

**LORA-ST-08** 🟢 Each SF12 symbol carries more bits than an SF7 symbol, yet SF12 is far slower. Why? [→ A](LORA-SelfTest-Answers.md#lora-st-08)

**LORA-ST-09** 🟡 What happens to symbol time, bit rate and sensitivity if you double the bandwidth at a fixed SF? [→ A](LORA-SelfTest-Answers.md#lora-st-09)

**LORA-ST-10** 🟢 What is the coding rate for, and what does it cost? [→ A](LORA-SelfTest-Answers.md#lora-st-10)

**LORA-ST-11** 🟡 Higher coding rate or higher Spreading Factor: which problem does each one solve? [→ A](LORA-SelfTest-Answers.md#lora-st-11)

**LORA-ST-12** 🟠 With $T_{sym}=2^{SF}/BW$ and $R_b=SF/T_{sym}$, compute the symbol time and raw bit rate at SF7 and SF12. [→ A](LORA-SelfTest-Answers.md#lora-st-12)

**LORA-ST-13** 🟠 What is the useful bit rate at SF7 and at SF12 once a 4/5 coding rate is applied? [→ A](LORA-SelfTest-Answers.md#lora-st-13)

---

## 3. Time on Air

**LORA-ST-14** 🟢 What is the Time on Air, and why is it the central quantity of a LoRaWAN link? [→ A](LORA-SelfTest-Answers.md#lora-st-14)

**LORA-ST-15** 🟡 Why can't you compute the Time on Air as "payload bits divided by bit rate"? [→ A](LORA-SelfTest-Answers.md#lora-st-15)

**LORA-ST-16** 🟡 Why does each frame start with a preamble, given that it costs airtime? [→ A](LORA-SelfTest-Answers.md#lora-st-16)

**LORA-ST-17** 🟢 A sensor sends one byte, yet 14 bytes go over the air. Where do the extra 13 come from, and why are they worth it? [→ A](LORA-SelfTest-Answers.md#lora-st-17)

**LORA-ST-18** 🟡 From SF7 to SF12 the symbol time grows 32 times, but the airtime of a 14-byte frame grows only about 25 times. Why? [→ A](LORA-SelfTest-Answers.md#lora-st-18)

**LORA-ST-19** 🟠 Number of symbols in a frame: $n=12.25+8+\lceil(8P-4SF+44)/(4SF)\rceil\cdot5$ for a payload of P bytes. Compute the Time on Air of a 14-byte payload at SF7. [→ A](LORA-SelfTest-Answers.md#lora-st-19)

**LORA-ST-20** 🟠 A sensor has 10 one-byte readings to send at SF7. Compare ten 14-byte frames (46.3 ms each) with one 23-byte frame (61.7 ms). What do you conclude? [→ A](LORA-SelfTest-Answers.md#lora-st-20)

**LORA-ST-21** 🟠 One byte of user data takes 46.3 ms at SF7 and 1,155 ms at SF12. What is the real user bit rate in each case, and why is it so far below the raw bit rate? [→ A](LORA-SelfTest-Answers.md#lora-st-21)

---

## 4. Airtime Limits

**LORA-ST-22** 🟢 What is a duty cycle, and why do regulators impose one? [→ A](LORA-SelfTest-Answers.md#lora-st-22)

**LORA-ST-23** 🟡 Why does the duty cycle hurt high Spreading Factors twice? [→ A](LORA-SelfTest-Answers.md#lora-st-23)

**LORA-ST-24** 🟡 Duty cycles apply per sub-band. A device has just used up its allowance on one channel. Why might it still be allowed to transmit immediately on another? [→ A](LORA-SelfTest-Answers.md#lora-st-24)

**LORA-ST-25** 🟡 What is the difference between a regulatory duty cycle and a network's fair-use policy? [→ A](LORA-SelfTest-Answers.md#lora-st-25)

**LORA-ST-26** 🟠 After a 46.3 ms frame under a 1 % duty cycle, how long must the device stay silent? And after a 1,155 ms frame? [→ A](LORA-SelfTest-Answers.md#lora-st-26)

**LORA-ST-27** 🟠 A sensor must send a frame every 10 s on a single sub-band with a 1 % duty cycle. Is that possible with 46.3 ms frames? With 1,155 ms frames? [→ A](LORA-SelfTest-Answers.md#lora-st-27)

**LORA-ST-28** 🟠 A network allows 30 s of uplink airtime per device per day. How many frames per day is that at 46.3 ms, and at 1,155 ms? [→ A](LORA-SelfTest-Answers.md#lora-st-28)

---

## 5. Inside the Modem

**LORA-ST-29** 🟡 Why does a LoRa demodulator multiply the received chirp by a down-chirp? [→ A](LORA-SelfTest-Answers.md#lora-st-29)

**LORA-ST-30** 🟡 After de-chirping, why is an FFT the natural next step, and why does it work so well in noise? [→ A](LORA-SelfTest-Answers.md#lora-st-30)

**LORA-ST-31** 🔴 Some tables give about 250 bps for SF12 at 125 kHz, while $SF\cdot BW/2^{SF}\cdot4/5$ gives 293 bps. Explain the gap. [→ A](LORA-SelfTest-Answers.md#lora-st-31)

**LORA-ST-32** 🔴 Why is low-data-rate optimization needed for very long symbols, and how does it change the airtime? [→ A](LORA-SelfTest-Answers.md#lora-st-32)

**LORA-ST-33** 🔴 After the preamble come two special chirps, and downlinks use inverted chirps. What is each for? [→ A](LORA-SelfTest-Answers.md#lora-st-33)

---

## 6. Energy

**LORA-ST-34** 🟢 What are the main drivers of a LoRaWAN device's energy consumption? [→ A](LORA-SelfTest-Answers.md#lora-st-34)

**LORA-ST-35** 🟡 Why can confirmed uplinks cost much more energy than unconfirmed ones? [→ A](LORA-SelfTest-Answers.md#lora-st-35)

**LORA-ST-36** 🟡 You want to save energy by lowering transmit power or Spreading Factor. What is the risk, and what makes it safe? [→ A](LORA-SelfTest-Answers.md#lora-st-36)

**LORA-ST-37** 🟠 At the same transmit power, how much more energy does a 14-byte frame use at SF12 (1,155 ms) than at SF7 (46.3 ms)? [→ A](LORA-SelfTest-Answers.md#lora-st-37)

**LORA-ST-38** 🔴 A 2,000 mAh battery powers a device sleeping at 2 µA, sending 4 frames per hour at 40 mA. Ignoring receive windows, estimate its life with 1.2 s frames (SF12) and 50 ms frames (SF7). What do you conclude? [→ A](LORA-SelfTest-Answers.md#lora-st-38)

---

## 7. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**LORA-MC-01** 🟡 Which statements are true?
- **A)** A higher SF widens the occupied bandwidth.
- **B)** SF + 1 doubles the symbol time.
- **C)** Doubling the bandwidth doubles the bit rate.
- **D)** A symbol's value is in the chirp's starting frequency. [→ A](LORA-SelfTest-Answers.md#lora-mc-01)

**LORA-MC-02** 🟠 For a small LoRaWAN frame, moving from SF12 to SF7…
- **A)** cuts the airtime by a large factor.
- **B)** makes the frame easier to detect at the edge of coverage.
- **C)** reduces the risk of collisions.
- **D)** saves battery. [→ A](LORA-SelfTest-Answers.md#lora-mc-02)

**LORA-MC-03** 🟡 Which statements about airtime limits are true?
- **A)** A duty-cycle limit can apply per sub-band.
- **B)** After a 1 s frame under a 1 % limit, a device stays silent for 99 s.
- **C)** A fair-use limit on airtime allows the same number of messages at any SF.
- **D)** A network's fair-use policy is not the same thing as a regulation. [→ A](LORA-SelfTest-Answers.md#lora-mc-03)

**LORA-MC-04** 🟡 Which statements about the coding rate are true?
- **A)** A 4/8 coding rate doubles the number of bits sent.
- **B)** It increases airtime.
- **C)** It can make a signal that is too weak decodable, just as a higher SF does.
- **D)** It helps against short bursts of interference. [→ A](LORA-SelfTest-Answers.md#lora-mc-04)
