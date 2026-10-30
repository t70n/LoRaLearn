# Subject 9 — Self-Test Questions: Designing an End-Device

*Answers: [DEV-SelfTest-Answers.md](DEV-SelfTest-Answers.md) · Levels: 🟢 beginner (core ideas) · 🟡 intermediate (reasoning) · 🟠 advanced (calculations and scenarios) · 🔴 expert (design and synthesis) · IDs: DEV-ST-07 = short-answer question 7, DEV-MC-02 = multiple choice 2*

> **Scope.** What a LoRaWAN device is made of, how the hardware and software can be divided, and how to choose between the options. Every question stands on its own: all the data you need is in the question. Answer in your own words before opening the answer.

---

## 1. Building Blocks

**DEV-ST-01** 🟢 What three things does any LoRaWAN device need, and what is each one responsible for? [→ A](DEV-SelfTest-Answers.md#dev-st-01)

**DEV-ST-02** 🟢 Why do most developers use an existing LoRaWAN stack rather than writing their own? [→ A](DEV-SelfTest-Answers.md#dev-st-02)

**DEV-ST-03** 🟡 Why is the receive-window timing a hard real-time constraint for a device? [→ A](DEV-SelfTest-Answers.md#dev-st-03)

**DEV-ST-04** 🟡 When a product moves to another region, why doesn't the application code change? [→ A](DEV-SelfTest-Answers.md#dev-st-04)

**DEV-ST-05** 🟠 Which block handles each task: (a) reading an I2C sensor; (b) opening a receive window one second after an uplink; (c) detecting a preamble; (d) sleeping between measurements; (e) computing the integrity code? [→ A](DEV-SelfTest-Answers.md#dev-st-05)

**DEV-ST-06** 🟠 The same product must ship in Europe and in the USA. What changes in each building block? [→ A](DEV-SelfTest-Answers.md#dev-st-06)

---

## 2. Dividing the Hardware

**DEV-ST-07** 🟢 What is the difference between a transceiver and a LoRaWAN module? [→ A](DEV-SelfTest-Answers.md#dev-st-07)

**DEV-ST-08** 🟡 One microcontroller running both the stack and the application saves energy and cost. What is the catch? [→ A](DEV-SelfTest-Answers.md#dev-st-08)

**DEV-ST-09** 🟢 What do you gain by driving a LoRaWAN module with simple text commands over a serial link? What does it cost? [→ A](DEV-SelfTest-Answers.md#dev-st-09)

**DEV-ST-10** 🟡 Why can even a very small 8-bit microcontroller use LoRaWAN in that setup? [→ A](DEV-SelfTest-Answers.md#dev-st-10)

**DEV-ST-11** 🟢 What is gained by integrating the radio into the microcontroller on a single chip? [→ A](DEV-SelfTest-Answers.md#dev-st-11)

**DEV-ST-12** 🟡 The very same module can be used in two different ways: with your own code inside, or with its factory firmware driven by another processor. What really differs? [→ A](DEV-SelfTest-Answers.md#dev-st-12)

**DEV-ST-13** 🟡 Why do many designs use a pre-certified module even when it costs more per unit? [→ A](DEV-SelfTest-Answers.md#dev-st-13)

**DEV-ST-14** 🟠 Choose an architecture: a team of two building 100 units in three months, with no radio experience. [→ A](DEV-SelfTest-Answers.md#dev-st-14)

**DEV-ST-15** 🟠 Choose an architecture: 100,000 units per year, tightest possible cost and size, and a strong firmware team. [→ A](DEV-SelfTest-Answers.md#dev-st-15)

**DEV-ST-16** 🟠 A data logger built around an existing 8-bit board must gain LoRaWAN in two weeks. What do you do? [→ A](DEV-SelfTest-Answers.md#dev-st-16)

**DEV-ST-17** 🟠 A battery device spends nearly all its time asleep. Why might two processors matter less than you would expect, and when do they matter? [→ A](DEV-SelfTest-Answers.md#dev-st-17)

**DEV-ST-18** 🔴 On a single-core chip, a sensor routine sometimes delays the opening of a receive window and downlinks are lost. How can it be fixed, and what does a dual-core chip change? [→ A](DEV-SelfTest-Answers.md#dev-st-18)

**DEV-ST-19** 🔴 Where should the root key of a device live, and how does that influence the choice of hardware? [→ A](DEV-SelfTest-Answers.md#dev-st-19)

**DEV-ST-20** 🔴 Compare the total cost of a cheap chip needing custom radio design with a dearer certified module for 1,000 and 1,000,000 units. [→ A](DEV-SelfTest-Answers.md#dev-st-20)

---

## 3. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**DEV-MC-01** 🟡 Which statements are true?
- **A)** A transceiver alone can join a LoRaWAN network.
- **B)** A module driven by text commands hides the protocol from the application.
- **C)** Integrating the radio on the microcontroller reduces board space.
- **D)** The application code is the region-specific part of a device. [→ A](DEV-SelfTest-Answers.md#dev-mc-01)

**DEV-MC-02** 🟡 Which statements about design trade-offs are true?
- **A)** The easiest option to program tends to cost more per unit.
- **B)** The cheapest option per unit tends to need the most firmware work.
- **C)** Two processors always use twice the energy.
- **D)** A stack and an application on one CPU can disturb each other. [→ A](DEV-SelfTest-Answers.md#dev-mc-02)

**DEV-MC-03** 🟢 Which statements about LoRaWAN stacks are true?
- **A)** A stack handles frames, keys and timing.
- **B)** Part of it depends on the region.
- **C)** It is needed only for class C devices.
- **D)** Certified devices must follow the specification. [→ A](DEV-SelfTest-Answers.md#dev-mc-03)
