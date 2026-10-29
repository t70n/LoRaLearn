# Subject 9 — Self-Test Answers: Designing an End-Device

*Questions: [DEV-SelfTest-Questions.md](DEV-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. Building Blocks and Stacks
📖 Review: [DEV Overview](../LoRaWAN-Mind_Map/End_Device/DEV_Overview.md) · [Building blocks & stacks](../LoRaWAN-Mind_Map/End_Device/Building_Blocks_Stacks.md)

### DEV-ST-01
(1) **User firmware** (sensors, calculations, wake-up and low-power transitions, UI) — unrelated to LoRaWAN; (2) a **LoRaWAN protocol stack**; (3) a **LoRa radio interface** (transceiver) [p.112][b112].

### DEV-ST-02
**One part of the stack** (the regional parameters it applies) and the **antenna design**; the transceiver itself can cover several regions [p.112][b112].

### DEV-ST-03
**LoRaMac-node** (Semtech): the most famous, for **all microcontrollers**, well maintained. **LMIC** (LoRa MAC in C): preferred on **Arduino** [p.112][b112].

### DEV-ST-04
When the device or module **already integrates a stack** — e.g. a LoRaWAN module driven by AT commands [p.112][b112].

---

## 2. The Four Architectures
📖 Review: [MCU + transceiver](../LoRaWAN-Mind_Map/End_Device/Arch_MCU_Transceiver.md) · [Standalone module](../LoRaWAN-Mind_Map/End_Device/Arch_Standalone_Module.md) · [MCU + LoRaWAN module](../LoRaWAN-Mind_Map/End_Device/Arch_MCU_Module.md) · [Wireless MCU](../LoRaWAN-Mind_Map/End_Device/Arch_Wireless_MCU.md)

### DEV-ST-05
**One microcontroller** runs both the **LoRaWAN stack** and the **user application**, and drives a LoRa **transceiver** (e.g. SX1262, which handles modulation and preamble detection) over **SPI** [p.112–113][b112].

### DEV-ST-06
✅ **Optimized power consumption**: a single MCU does everything. ❌ **Complex**: you must dive into the stack and make sure stack and application, running on the same MCU, **don't interfere** or steal each other's **resources** [p.113][b113].

### DEV-ST-07
**P-NUCLEO-LRWAN1**: an **STM32L073** (Cortex-M0+) with an **SX1272** transceiver [p.113][b113].

### DEV-ST-08
A small board carrying the **transceiver and a few components** (e.g. a NiceRF module), useful after prototyping when you design your own PCB without a well-equipped RF soldering workshop [p.114][b114].

### DEV-ST-09
One module containing a **microcontroller** (your application firmware **and** the stack) and a **transceiver**, exposing peripherals (**ADC, I2C, UART, GPIO**) for sensors. Simpler hardware than architecture 1, same software challenge [p.114][b114].

### DEV-ST-10
Module **Murata CMWX1ZZABZ** (needs only an antenna with impedance matching); board ST **Discovery B-L072Z-LRWAN1** [p.115–116][b115].

### DEV-ST-11
Your microcontroller runs **only the application**; an external **LoRaWAN module** runs the **whole protocol** and is driven over a **serial link** with **AT commands** [p.116–117][b116].

### DEV-ST-12
The stack runs **on the module** and uses **none** of the application MCU's resources. The price: **two microcontrollers** → higher **cost** and **consumption** [p.116–117][b116].

### DEV-ST-13
Modules: **RAK Wireless RAK3172**, **Murata CMWX1ZZABZ** with AT-command firmware. Board: **Arduino MKR WAN 1310** (Atmel 32-bit MCU + CMWX1ZZABZ) [p.116–117][b116].

### DEV-ST-14
It is the **first microcontroller with an integrated LoRa transceiver**, on the **same silicon die**. Flavours: **single core (STM32WLEx)** and **dual core (STM32WL5x)**, where stack and application can be separated [p.117–118][b117].

### DEV-ST-15
It is the best in **cost, power consumption and footprint** [p.118][b118].

---

## 3. Comparison and Choices
📖 Review: [Comparing the four](../LoRaWAN-Mind_Map/End_Device/Architecture_Comparison.md) · [DEV exercises](../LoRaWAN-Mind_Map/End_Device/Self_Test/DEV_Exercises.md)

### DEV-ST-16
| | Footprint | Cost | Code complexity |
|---|---|---|---|
| MCU + transceiver | medium | high | high |
| Standalone module | low | medium | high |
| MCU + LoRaWAN module | high | very high | **low** |
| Wireless MCU | **very low** | **low** | high |

[p.119][b119]

### DEV-ST-17
**Who writes the firmware inside it.** Architecture 2: **your** application and the stack run in the module. Architecture 3: the module runs **its own** LoRaWAN firmware and **another MCU** drives it with **AT commands** [p.114–117][b114].

### DEV-ST-18
The **wireless MCU (STM32WL)**: lowest **cost** and **footprint**, and the team can handle its **high code complexity** [p.118–119][b118].

### DEV-ST-19
**MCU + LoRaWAN module**: keep the 8-bit MCU, add a module, send **AT commands** — the **lowest code complexity** [p.117][b117], [p.119][b119].

### DEV-ST-23
(a) **user firmware** · (b) **stack** · (c) **radio** (transceiver) · (d) **user firmware** · (e) **stack** [p.112–113][b112].

### DEV-ST-24
**User firmware**: nothing. **Stack**: its **region-specific** part (channels, data rates, power, duty cycle or dwell time). **Radio**: the transceiver can be multi-region, but the **antenna design is region-specific** [p.112][b112].

### DEV-ST-20
⭐ **Cortex-M4** for the user application, **Cortex-M0+** for the radio and LoRaWAN stack, communicating through inter-core messaging — timing-critical stack code is isolated from the application.

### DEV-ST-21
⭐ Any two of: Semtech **LoRa Basics Modem**, **RadioLib** (Arduino), **Zephyr**'s LoRaWAN subsystem, **MCCI LMIC** (the maintained Arduino LMIC).

### DEV-ST-22
⭐ An **STM32L072** microcontroller and an **SX1276** LoRa transceiver.

---

## 4. Multiple Choice
📖 Review: [DEV Overview](../LoRaWAN-Mind_Map/End_Device/DEV_Overview.md)

### DEV-MC-01
**Key:** A T · B T · C F · D F
- **A — True.** [p.113][b113].
- **B — True.** [p.116–117][b116].
- **C — False.** Same silicon die [p.117][b117].
- **D — False.** The **stack** (in part) and the **antenna** are region-specific, not the user firmware [p.112][b112].

### DEV-MC-02
**Key:** A T · B F · C T · D T
- **A, C, D — True.** Table 29 [p.119][b119].
- **B — False.** The wireless MCU has the **lowest** cost; the MCU + LoRaWAN module the highest.

### DEV-MC-03
**Key:** A T · B T · C T · D F
- **A, B, C — True.** [p.112][b112].
- **D — False.** A certified device **must stick to the specification** [p.112][b112].

<!-- refs:start -->

[b112]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=112 "Book, PDF p.112"
[b113]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=113 "Book, PDF p.113"
[b114]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=114 "Book, PDF p.114"
[b115]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=115 "Book, PDF p.115"
[b116]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=116 "Book, PDF p.116"
[b117]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=117 "Book, PDF p.117"
[b118]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=118 "Book, PDF p.118"
[b119]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=119 "Book, PDF p.119"

<!-- refs:end -->
