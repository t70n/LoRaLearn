# Building Blocks & LoRaWAN Stacks

*DEV · Book Ch. 8 intro, §8.1 · [p.112][b112] · 🎯 Core*

> **In one sentence:** A LoRaWAN end-device needs three things — **user firmware** (the actual product), a **LoRaWAN stack** (the protocol, partly region-specific) and a **LoRa radio** (transceiver + region-specific antenna); unless your module ships a stack, you integrate one, usually Semtech's **LoRaMac-node** or, on Arduino, **LMIC**.

## The three blocks ([p.112][b112])

| Block | Content | LoRaWAN-specific? |
|---|---|---|
| **1. User firmware** | sensor measurement, calculations, **wake-up and low-power transitions**, user interface (push button, LED…), anything the client needs | **no** |
| **2. LoRaWAN protocol stack** | runs the **sequential MAC-layer routine** to transmit data; a **certified** device must stick to the spec; **one part is region-specific** | yes |
| **3. LoRa radio interface** | a **transceiver** modulates the RF signal (LoRa PHY); it can cover **multiple regions**, but the **antenna design is region-specific** | yes (PHY) |

## Available stacks (§8.1 · [p.112][b112])
- If the device already integrates a stack (module with LoRaWAN firmware) → nothing to integrate. Otherwise you must integrate one:

| Stack | Notes |
|---|---|
| **LoRaMac-node™** (Semtech) | the most famous; **all microcontrollers**; very well maintained; follows the LoRaWAN specification |
| **LMIC** (LoRa MAC In C) | the **preferred stack on Arduino** boards |
| **STMicroelectronics** stack | based on LoRaMac-node, improved for **STM32** |
| **Arm Mbed** stack | proposed by Arm (not open source) |

## ⚠️ Traps
- The **region-specific** parts are the stack's regional layer (channels, DR, duty cycle…) and the **antenna** — not the user firmware.
- A stack and the application **share** the MCU in architectures 1, 2 and 4 → timing and resource conflicts are your problem.

## 🚀 Beyond the book
- Semtech now also maintains **LoRa Basics Modem** (a newer device stack); the Arduino world mostly uses **MCCI LMIC** or **RadioLib**; **Zephyr RTOS** ships a LoRaWAN subsystem based on LoRaMac-node.
- Check the stack's **LoRaWAN version** (1.0.3, 1.0.4, 1.1) and **Regional Parameters** version: the server registration must match ([Configuration steps](../Networks_Servers/Configuration_Steps.md)).

## 🔗 Links
- → [MCU + transceiver](./Arch_MCU_Transceiver.md) · related: [Energy consumption](../LoRa_PHY/Energy_Consumption.md) · [Regional Parameters](../LoRaWAN_MAC/Regional_Parameters.md)

<!-- refs:start -->

[b112]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=112 "Book, PDF p.112"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › What a device needs · sheet 3/9  
⬅️ [DEV Glossary](DEV_Glossary.md) · 🗺️ [DEV Overview](DEV_Overview.md) · ➡️ [MCU + transceiver](Arch_MCU_Transceiver.md)
<!-- nav:end -->
