# Architecture 1 — Microcontroller + Transceiver

*DEV · Book §8.2 · [p.112–114][b112] · 🎯 Core*

> **In one sentence:** **One microcontroller** runs **both** the LoRaWAN stack and the user application and drives a LoRa **transceiver** over **SPI** — the most power-efficient design, but the hardest to get right because stack and application share one MCU.

## The architecture (Figure 130 · [p.113][b113])
```
 [ MCU: LoRaWAN stack + user application ] ──SPI──► [ LoRa transceiver (e.g. SX1262) ] ── antenna
```
- The **transceiver** handles the **physical** part: modulation, **preamble detection**…
- The **stack** (software in the MCU) handles the **whole LoRaWAN standard**.
- Requires a **LoRaWAN stack** for your MCU ([Stacks](./Building_Blocks_Stacks.md)).

## Pros and cons ([p.113][b113])

| ✅ | ❌ |
|---|---|
| **optimized power consumption**: a **single MCU** manages everything | **complex**: you must dive into the stack |
| | stack and application run on the **same MCU at the same time** → make sure **one doesn't interfere** with the other or **take its resources** |

## Development board (§8.2.2 · [p.113][b113])
**P-NUCLEO-LRWAN1** (STMicroelectronics): **STM32L073** (Cortex-M0+) + **SX1272** transceiver (Figure 131). Many other boards for Semtech transceivers on Semtech's website.

## Going to production (§8.2.3 · [p.114][b114])
After prototyping, design your **own PCB**; soldering RF parts needs a reasonably **equipped workshop** → **breakout boards** with the transceiver and a few components (e.g. **NiceRF** module, Figure 132) are a convenient middle way.

## ⚠️ Traps
- "Power-optimized" because there is **one** MCU — not because the transceiver is special.
- SPI drives the **transceiver**, not a LoRaWAN module (that's architecture 3, over a serial link).

## 🔗 Links
- ← [Building blocks & stacks](./Building_Blocks_Stacks.md) · → [Standalone module](./Arch_Standalone_Module.md)

<!-- refs:start -->

[b112]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=112 "Book, PDF p.112"
[b113]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=113 "Book, PDF p.113"
[b114]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=114 "Book, PDF p.114"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › Four architectures · sheet 4/9  
⬅️ [Building blocks & LoRaWAN stacks](Building_Blocks_Stacks.md) · 🗺️ [DEV Overview](DEV_Overview.md) · ➡️ [Standalone LoRaWAN module](Arch_Standalone_Module.md)
<!-- nav:end -->
