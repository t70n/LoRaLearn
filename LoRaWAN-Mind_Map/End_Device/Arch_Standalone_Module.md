# Architecture 2 — Standalone LoRaWAN Module

*DEV · Book §8.3 · [p.114–116][b114] · 🎯 Core*

> **In one sentence:** A **standalone module** packs the **microcontroller** (running **your** application **and** the stack) and the **transceiver** in one component with sensor-ready peripherals — simpler hardware than architecture 1, but the same software challenge.

## The architecture (Figure 133 · [p.114–115][b114])
```
 ┌──────────── LoRaWAN standalone module ────────────┐
 │ [ MCU: stack + user application ] ──SPI──► [ transceiver ] │── antenna
 └───────── ADC · I2C · UART · GPIO → sensors ───────────┘
```
- The transceiver is **not inside the MCU** (unlike [architecture 4](./Arch_Wireless_MCU.md)), but for the **programmer** this changes barely anything.
- ✅ **Simplifies the hardware** of architecture 1.
- ❌ You still manage the **proximity of application firmware and stack** on the same MCU.
- The module exposes **ADC, I2C, UART, GPIO…** for the sensors.

## Example module (§8.3.2 · [p.115][b115])
**Murata CMWX1ZZABZ**: works standalone, needing nothing but the **antenna with its impedance-matching circuit** (Figures 134–135). Other modules add an **SMA connector** for the antenna.

## Development board (§8.3.3 · [p.116][b116])
ST **Discovery B-L072Z-LRWAN1**, built around the CMWX1ZZABZ (Figure 136).

## ⚠️ Traps
- Same Murata part, two architectures: **your firmware inside it** = standalone module (here); **Murata's AT firmware inside it, driven from another MCU** = [architecture 3](./Arch_MCU_Module.md).

## 🚀 Beyond the book
- Inside the CMWX1ZZABZ: an **STM32L072** MCU and an **SX1276** transceiver (that's why ST's STM32 LoRaWAN expansion software targets it).

## 🔗 Links
- ← [MCU + transceiver](./Arch_MCU_Transceiver.md) · → [MCU + LoRaWAN module](./Arch_MCU_Module.md)

<!-- refs:start -->

[b114]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=114 "Book, PDF p.114"
[b115]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=115 "Book, PDF p.115"
[b116]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=116 "Book, PDF p.116"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › Four architectures · sheet 5/9  
⬅️ [MCU + transceiver](Arch_MCU_Transceiver.md) · 🗺️ [DEV Overview](DEV_Overview.md) · ➡️ [MCU + LoRaWAN module (AT commands)](Arch_MCU_Module.md)
<!-- nav:end -->
