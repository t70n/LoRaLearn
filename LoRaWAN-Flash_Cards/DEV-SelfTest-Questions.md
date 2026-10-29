# Subject 9 — Self-Test Questions: Designing an End-Device

*Answers: [DEV-SelfTest-Answers.md](DEV-SelfTest-Answers.md) · Levels: 🟢 beginner (recall) · 🟡 intermediate (distinctions) · 🟠 advanced (application) · 🔴 expert (synthesis, beyond the book) · IDs: DEV-ST-07 = DEV deck, question 7*

> **Scope.** Book Ch. 8 "Designing your own LoRaWAN end-device" (§8.1–8.6). 🔴 ⭐ = beyond the book.

---

## 1. Building Blocks and Stacks

**DEV-ST-01** 🟢 Which three building blocks does a LoRaWAN end-device need? [→ A](DEV-SelfTest-Answers.md#dev-st-01)

**DEV-ST-02** 🟡 Which parts of a device are region-specific? [→ A](DEV-SelfTest-Answers.md#dev-st-02)

**DEV-ST-03** 🟢 Name the two best-known LoRaWAN stacks and where each one is preferred. [→ A](DEV-SelfTest-Answers.md#dev-st-03)

**DEV-ST-04** 🟡 When don't you need to integrate a LoRaWAN stack yourself? [→ A](DEV-SelfTest-Answers.md#dev-st-04)

---

## 2. The Four Architectures

**DEV-ST-05** 🟢 Describe architecture 1, "microcontroller + transceiver". [→ A](DEV-SelfTest-Answers.md#dev-st-05)

**DEV-ST-06** 🟡 Give the advantage and the main difficulty of architecture 1. [→ A](DEV-SelfTest-Answers.md#dev-st-06)

**DEV-ST-07** 🟢 Which ST development pack illustrates architecture 1, and what does it contain? [→ A](DEV-SelfTest-Answers.md#dev-st-07)

**DEV-ST-08** 🟢 What is a breakout board, and when is it useful? [→ A](DEV-SelfTest-Answers.md#dev-st-08)

**DEV-ST-09** 🟢 Describe a standalone LoRaWAN module (architecture 2). [→ A](DEV-SelfTest-Answers.md#dev-st-09)

**DEV-ST-10** 🟢 Which module and which development board illustrate architecture 2? [→ A](DEV-SelfTest-Answers.md#dev-st-10)

**DEV-ST-11** 🟢 Describe architecture 3, "microcontroller + LoRaWAN module". [→ A](DEV-SelfTest-Answers.md#dev-st-11)

**DEV-ST-12** 🟡 Why can architecture 3 use even an 8-bit microcontroller, and what does it cost? [→ A](DEV-SelfTest-Answers.md#dev-st-12)

**DEV-ST-13** 🟢 Give two modules and one development board for architecture 3. [→ A](DEV-SelfTest-Answers.md#dev-st-13)

**DEV-ST-14** 🟢 What is special about the STM32WL, and what are its two flavours? [→ A](DEV-SelfTest-Answers.md#dev-st-14)

**DEV-ST-15** 🟡 Why does the book call the wireless microcontroller "the most interesting solution"? [→ A](DEV-SelfTest-Answers.md#dev-st-15)

---

## 3. Comparison and Choices

**DEV-ST-16** 🟢 Give the Table 29 ratings (footprint, cost, code complexity) of the four architectures. [→ A](DEV-SelfTest-Answers.md#dev-st-16)

**DEV-ST-17** 🟡 The same Murata CMWX1ZZABZ appears in architectures 2 and 3. What makes the difference? [→ A](DEV-SelfTest-Answers.md#dev-st-17)

**DEV-ST-18** 🟠 A product will ship 10,000 units a year and needs the lowest BOM cost and smallest size; the team has strong firmware skills. Which architecture? [→ A](DEV-SelfTest-Answers.md#dev-st-18)

**DEV-ST-19** 🟠 A data logger built on an existing 8-bit board must get LoRaWAN within two weeks, without a LoRaWAN expert. Which architecture? [→ A](DEV-SelfTest-Answers.md#dev-st-19)

**DEV-ST-23** 🟠 Which block — user firmware, LoRaWAN stack or LoRa radio — handles: (a) reading an I2C sensor; (b) opening RX1 one second after an uplink; (c) detecting a preamble; (d) sleeping between measurements; (e) computing the MIC? [→ A](DEV-SelfTest-Answers.md#dev-st-23)

**DEV-ST-24** 🟠 The same product must ship in Europe (EU868) and in the USA (US915). What changes in each building block? [→ A](DEV-SelfTest-Answers.md#dev-st-24)

**DEV-ST-20** 🔴 ⭐ How are the two cores of an STM32WL5x typically split? [→ A](DEV-SelfTest-Answers.md#dev-st-20)

**DEV-ST-21** 🔴 ⭐ Name two device stacks or libraries, beyond LoRaMac-node and LMIC, that are common today. [→ A](DEV-SelfTest-Answers.md#dev-st-21)

**DEV-ST-22** 🔴 ⭐ What is inside the Murata CMWX1ZZABZ module? [→ A](DEV-SelfTest-Answers.md#dev-st-22)

---

## 4. Multiple Choice

> Mark **every** option A–D True or False; one or more may be true.

**DEV-MC-01** 🟡 Which statements about the architectures are true?
- **A)** In architecture 1, the MCU drives the transceiver over SPI.
- **B)** In architecture 3, the MCU sends AT commands over a serial link.
- **C)** The STM32WL has its LoRa radio on a separate die.
- **D)** The user firmware is region-specific. [→ A](DEV-SelfTest-Answers.md#dev-mc-01)

**DEV-MC-02** 🟡 According to Table 29:
- **A)** the MCU + LoRaWAN module has the lowest code complexity.
- **B)** the wireless MCU has the highest cost.
- **C)** the standalone module has a low footprint.
- **D)** the MCU + transceiver has a medium footprint. [→ A](DEV-SelfTest-Answers.md#dev-mc-02)

**DEV-MC-03** 🟢 Which statements about LoRaWAN stacks are true?
- **A)** LoRaMac-node is developed by Semtech.
- **B)** LMIC is the preferred stack on Arduino boards.
- **C)** ST's stack is based on LoRaMac-node.
- **D)** A LoRaWAN-certified device may deviate from the specification. [→ A](DEV-SelfTest-Answers.md#dev-mc-03)
