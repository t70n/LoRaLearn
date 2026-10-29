# DEV Glossary — designing an end-device

*Every term of Book Ch. 8, compact.*

## 1 · Building blocks — [§8 intro p.112][b112]
- **User firmware** — sensor measurement, calculations, wake-up and low-power transitions, user interface (push button, LED) — unrelated to LoRaWAN.
- **LoRaWAN protocol stack** — software running the MAC-layer routine; must follow the specification if the device is **certified**; partly **region-specific**.
- **LoRa radio interface (transceiver)** — modulates the RF signal (LoRa PHY); can cover several regions; the **antenna design is region-specific**.

## 2 · Stacks — [§8.1 p.112][b112]
- **LoRaMac-node** — Semtech's stack, for all microcontrollers, well maintained, follows the specification.
- **LMIC (LoRa MAC in C)** — preferred stack on **Arduino** boards.
- **STMicroelectronics stack** — based on LoRaMac-node, tuned for **STM32**.
- **Arm Mbed stack** — LoRaWAN stack of Mbed OS (not open source).

## 3 · Architectures — [§8.2–8.6 p.112–119][b112]
- **MCU + transceiver** — one microcontroller runs **stack + application** and drives the transceiver over **SPI**.
- **SPI** — synchronous serial bus between MCU and transceiver.
- **SX1262 / SX1272** — Semtech LoRa transceivers (physical part: modulation, preamble detection…).
- **P-NUCLEO-LRWAN1** — ST development pack: **STM32L073** (Cortex-M0+) + **SX1272**.
- **Breakout board** — small board carrying the transceiver and a few components (e.g. **NiceRF** module).
- **Standalone LoRaWAN module** — MCU (with **your** firmware + stack) + transceiver in **one module**, exposing peripherals (**ADC, I2C, UART, GPIO**).
- **Murata CMWX1ZZABZ** — module integrating an MCU and a LoRa transceiver; needs only an antenna and its impedance matching.
- **B-L072Z-LRWAN1** — ST Discovery board built around the Murata module.
- **MCU + LoRaWAN module** — your MCU runs only the application and drives a module that runs the whole LoRaWAN protocol over a **serial link**.
- **AT commands** — text commands sent over UART to a modem/module ("join", "send"…).
- **RAK3172** — RAK Wireless module (STM32WL inside), usable with AT commands.
- **Arduino MKR WAN 1310** — Atmel 32-bit MCU + Murata CMWX1ZZABZ.
- **Wireless MCU** — MCU with an **integrated LoRa transceiver** on the same die.
- **STM32WL** — first MCU with integrated LoRa; **single core (STM32WLEx)** or **dual core (STM32WL5x)**.
- **Nucleo STM32WL** — ST development board for the STM32WL.
- **LoRa-E5** — Seeed Studio module based on the STM32WL.
- **Footprint / cost / code complexity** — the three criteria of Table 29.

<!-- refs:start -->

[b112]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=112 "Book, PDF p.112"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › 📖 Study guide · sheet 2/9  
⬅️ [DEV Overview](DEV_Overview.md) · ➡️ [Building blocks & LoRaWAN stacks](Building_Blocks_Stacks.md)
<!-- nav:end -->
