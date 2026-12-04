# Comparing the Four Architectures

*DEV · Book §8.6 · [p.118–119][b118] · 🎯 Core*

> **In one sentence:** No architecture wins everywhere: the **AT-command module** is the **easiest to code** but the **largest and most expensive**; the **wireless MCU** is the **smallest and cheapest** but needs real firmware work.

## Table 29 ([p.119][b119]) — qualitative, "not quantified"

| | MCU + transceiver | LoRa standalone module | MCU + LoRa module | Wireless MCU |
|---|---|---|---|---|
| **Footprint** | medium | low | high | **very low** |
| **Cost** | high | medium | **very high** | **low** |
| **Code complexity** | high | high | **low** | high |

## How to choose (synthesis of Ch. 8)

| If you… | Pick |
|---|---|
| want to focus on the **application** only, small series, any MCU | **MCU + LoRaWAN module** (AT commands) |
| want **simple hardware** and accept stack integration | **standalone module** |
| optimize **power** with full control, have RF/PCB skills | **MCU + transceiver** |
| target **volume**: lowest cost, power and size | **wireless MCU (STM32WL)** |

## ⚠️ Traps
- **Cost** in Table 29 is the **bill of materials**, not the engineering effort: the "low cost" options have **high code complexity**.
- Two MCUs (architecture 3) cost **energy** too ([p.117][b117]).

## 🔗 Links
- ← [Wireless MCU](./Arch_Wireless_MCU.md) · → back to the [DEV Overview](./DEV_Overview.md) · practice: [DEV exercises](./Self_Test/DEV_Exercises.md)

<!-- refs:start -->

[b117]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=117 "Book, PDF p.117"
[b118]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=118 "Book, PDF p.118"
[b119]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=119 "Book, PDF p.119"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › Four architectures · sheet 8/9  
⬅️ [Wireless MCU (STM32WL)](Arch_Wireless_MCU.md) · 🗺️ [DEV Overview](DEV_Overview.md) · ➡️ [DEV exercises](Self_Test/DEV_Exercises.md)
<!-- nav:end -->
