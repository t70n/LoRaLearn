# Architecture 3 — Microcontroller + LoRaWAN Module (AT commands)

*DEV · Book §8.4 · [p.116–117][b116] · 🎯 Core*

> **In one sentence:** Your microcontroller runs **only the application** and sends **AT commands** over a **serial link** to a **LoRaWAN module** that runs the **entire protocol** — the simplest to program (any MCU, even 8-bit), but **two MCUs** mean more cost and consumption.

## The architecture (Figure 137 · [p.116][b116])
```
 [ your MCU: user application ] ──serial link (AT commands)──► [ LoRaWAN module: MCU + stack | LoRa transceiver ] ── antenna
```
- The module is **the same type** as in architecture 2, but it runs its **own** LoRaWAN firmware.
- **Any microcontroller (even 8-bit)** works: the stack runs on the module and uses **none of the application MCU's resources**.

## Example modules (§8.4.2 · [p.116–117][b116])
- **RAK Wireless RAK3172**.
- **Murata CMWX1ZZABZ** with a firmware that answers a set of **AT commands** sent by a master over a serial link (Figure 138).
- **Libraries** exist to use the AT commands.

## Pros and cons ([p.117][b117])

| ✅ | ❌ |
|---|---|
| **considerable simplicity**: nothing to manage in the LoRaWAN protocol | **two microcontrollers** (application + module) |
| send a simple **AT command** and focus on the **user application** | higher **price** and higher **consumption** |

## Development board (§8.4.3 · [p.117][b117])
**Arduino MKR WAN 1310**: Atmel 32-bit MCU + **CMWX1ZZABZ** module (Figure 139).

## ⚠️ Traps
- The link to the module is a **serial (UART) link with AT commands**, not SPI.
- Table 29: **lowest code complexity** but **highest cost** and **largest footprint**.

## 🚀 Beyond the book
- Typical AT flow (syntax varies by vendor): set the keys/EUIs (`AT+DEVEUI=…`, `AT+APPKEY=…`), choose OTAA, `AT+JOIN`, then `AT+SEND=<port>:<hex>`; read downlinks from the module's responses.
- The RAK3172 is itself STM32WL-based: with custom firmware it becomes [architecture 4](./Arch_Wireless_MCU.md).

## 🔗 Links
- ← [Standalone module](./Arch_Standalone_Module.md) · → [Wireless MCU](./Arch_Wireless_MCU.md)

<!-- refs:start -->

[b116]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=116 "Book, PDF p.116"
[b117]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=117 "Book, PDF p.117"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › Four architectures · sheet 6/9  
⬅️ [Standalone LoRaWAN module](Arch_Standalone_Module.md) · 🗺️ [DEV Overview](DEV_Overview.md) · ➡️ [Wireless MCU (STM32WL)](Arch_Wireless_MCU.md)
<!-- nav:end -->
