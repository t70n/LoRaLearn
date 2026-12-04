# Subject 9 — Designing an End-Device (Overview & Study Guide)

*Source: Book Ch. 8 "Designing your own LoRaWAN end-device" ([p.112–119][b112]) · p. = PDF page*

> **One sentence:** Every LoRaWAN device needs **user firmware**, a **LoRaWAN stack** (LoRaMac-node, LMIC…) and a **LoRa radio**; the four hardware architectures — **MCU + transceiver**, **standalone module**, **MCU + LoRaWAN module driven by AT commands**, **wireless MCU (STM32WL)** — trade **footprint, cost and code complexity**, the wireless MCU being the best on cost, power and size.

## The storyline

```
 A DEVICE = (1) USER FIRMWARE (sensors, low power, UI — nothing LoRaWAN)
          + (2) LoRaWAN STACK (MAC routine, region-specific part, certification)
          + (3) LoRa RADIO (transceiver, multi-region; antenna region-specific)
 STACKS: Semtech LoRaMac-node (any MCU) · LMIC (Arduino) · ST's (from LoRaMac-node) · Arm Mbed
 ARCHITECTURES
   1 MCU + transceiver (SPI): one MCU runs stack + app → efficient but complex  (P-NUCLEO-LRWAN1)
   2 standalone module: MCU + radio in one module, your code inside           (Murata CMWX1ZZABZ, B-L072Z-LRWAN1)
   3 MCU + LoRaWAN module: your MCU sends AT commands over UART → simple, 2 MCUs (RAK3172, MKR WAN 1310)
   4 wireless MCU: radio on the same die, single or dual core → cheapest, lowest power, smallest (STM32WL, LoRa-E5)
 TABLE 29: footprint · cost · code complexity
```

## Table of contents

| Section | Sheets |
|---|---|
| **What a device needs** | [Building blocks & stacks](./Building_Blocks_Stacks.md) |
| **Four architectures** | [MCU + transceiver](./Arch_MCU_Transceiver.md) · [Standalone module](./Arch_Standalone_Module.md) · [MCU + LoRaWAN module](./Arch_MCU_Module.md) · [Wireless MCU](./Arch_Wireless_MCU.md) · [Comparison](./Architecture_Comparison.md) |
| **Practice** | [DEV exercises](./Self_Test/DEV_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/DEV-SelfTest-Questions.md) |

## Comparison (Table 29 · [p.119][b119])

| | MCU + transceiver | Standalone module | MCU + LoRaWAN module | Wireless MCU |
|---|---|---|---|---|
| Footprint | medium | low | high | **very low** |
| Cost | high | medium | **very high** | **low** |
| Code complexity | high | high | **low** | high |

## Take-home messages
1. The user firmware has **nothing to do** with LoRaWAN; the stack and the radio do ([p.112][b112]).
2. Part of the **stack** and the **antenna** are **region-specific**; the transceiver can be multi-region ([p.112][b112]).
3. Running stack + application on **one MCU** is power-efficient but you must keep them from **stealing resources** from each other ([p.113][b113]).
4. An **AT-command module** hides LoRaWAN completely, at the price of **two MCUs** (cost, consumption) ([p.117][b117]).
5. The **STM32WL** puts MCU and LoRa radio **on the same silicon die**: best **cost, power, footprint** ([p.117–118][b117]).

## ⚠️ Traps
- "Standalone module" (your firmware runs **inside** the module) ≠ "LoRaWAN module" (the module runs its own firmware; you talk to it in **AT commands**) — even when it is the **same Murata part**.
- The **cheapest** option (wireless MCU) is not the **simplest** to code.
- Table 29 values are **qualitative** ("not quantified").

## 🚀 For advanced users
- Semtech's newer device stack is **LoRa Basics Modem**; **RadioLib** (Arduino) and **Zephyr**'s LoRaWAN subsystem are popular alternatives; MCCI maintains the Arduino LMIC.
- Other integrated options: Microchip **SAM R34** (MCU + LoRa radio in one package), Semtech **LR1110/LR1120** (LoRa + GNSS/Wi-Fi scanning for geolocation).
- **LoRaWAN Certification** (LoRa Alliance) tests the stack's conformance — easier with a pre-certified module.

## 🔗 Neighbours
← [APP Overview](../Data_Export/APP_Overview.md) · → back to the [mind map](../LoRaWAN_MarkMap.md) · [Start here](../Start_Here.md)

<!-- refs:start -->

[b112]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=112 "Book, PDF p.112"
[b113]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=113 "Book, PDF p.113"
[b117]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=117 "Book, PDF p.117"
[b119]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=119 "Book, PDF p.119"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › 📖 Study guide · sheet 1/9  
⬅️ [APP exercises](../Data_Export/Self_Test/APP_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [DEV Glossary](DEV_Glossary.md)
<!-- nav:end -->
