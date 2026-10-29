# Architecture 4 — Wireless LoRaWAN Microcontroller (STM32WL)

*DEV · Book §8.5 · [p.117–118][b117] · 🎯 Core*

> **In one sentence:** The **STM32WL** is the first microcontroller with a **LoRa transceiver on the same silicon die**; stack and application run on the same chip — separable on the **dual-core** version — making it the best option for **cost, power consumption and footprint**.

## The STM32WL (Figure 140 · [p.117–118][b117])
- Developed by **STMicroelectronics**: **first MCU with an integrated LoRa transceiver**.
- Two flavours: **single core (STM32WLEx)** or **dual core (STM32WL5x)**.
- The LoRaWAN stack and the user firmware live in the **same MCU**, but can be **separated** on the **dual-core** part.
- Built on the **same silicon die** (Figure 140: STM32L4-class MCU + LoRa/(G)FSK/(G)MSK/BPSK radio + Arm Cortex-M0+ (dual core) + security).
- "The **most interesting** solution in terms of **cost, power consumption and footprint**."

## Boards and modules (§8.5.2 · [p.118][b118])
- ST's own **Nucleo** board for the STM32WL (Figure 141).
- STM32WL **modules** for prototyping: **RAK3172** (RAK Wireless) and **LoRa-E5** (Seeed Studio) (Figure 142).

## ⚠️ Traps
- Integrated radio ≠ integrated stack: you still **integrate a stack** (ST provides one based on LoRaMac-node) → **code complexity stays high** (Table 29).
- Single-core: application and stack **share** one core, as in architecture 1.

## 🚀 Beyond the book
- Dual-core STM32WL5x: **Cortex-M4** for the application, **Cortex-M0+** for the radio/stack — a clean split with inter-core messaging.
- The integrated radio is derived from the **SX126x** family (same sensitivity class as the SX1262).

## 🔗 Links
- ← [MCU + LoRaWAN module](./Arch_MCU_Module.md) · → [Comparing the four](./Architecture_Comparison.md)

<!-- refs:start -->

[b117]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=117 "Book, PDF p.117"
[b118]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=118 "Book, PDF p.118"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › Four architectures · sheet 7/9  
⬅️ [MCU + LoRaWAN module (AT commands)](Arch_MCU_Module.md) · 🗺️ [DEV Overview](DEV_Overview.md) · ➡️ [Comparing the four](Architecture_Comparison.md)
<!-- nav:end -->
