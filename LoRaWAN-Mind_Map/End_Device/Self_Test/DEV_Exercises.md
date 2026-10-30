# DEV — Exercises (answers hidden: click ▸ to reveal)

*Design exercises on end-device hardware and software*

---

**E1 — Sort the tasks.** Which block — user firmware, LoRaWAN stack or LoRa radio — handles: (a) reading an I2C temperature sensor; (b) opening RX1 one second after an uplink; (c) detecting a preamble; (d) going to sleep between measurements; (e) computing the MIC?
<details><summary>Answer</summary>

(a) **user firmware** · (b) **stack** · (c) **radio** (transceiver) · (d) **user firmware** · (e) **stack**. → [Building blocks](../Building_Blocks_Stacks.md)
</details>

**E2 — Name the architecture.** (a) a small 8-bit MCU sends `AT+JOIN` over a serial port to a module; (b) your code runs on a chip with the radio built in; (c) your code runs inside a module containing an MCU and a radio; (d) an MCU talks over SPI to a radio chip.
<details><summary>Answer</summary>

(a) **MCU + LoRaWAN module** · (b) **wireless MCU** · (c) **standalone module** · (d) **MCU + transceiver**. → [Comparison](../Architecture_Comparison.md)
</details>

**E3 — Why can an 8-bit MCU do LoRaWAN?** An 8-bit MCU can't run a LoRaWAN stack. How can it still drive a LoRaWAN device?
<details><summary>Answer</summary>

The **whole LoRaWAN protocol** (MAC, AES, timing) runs **on the module**; the 8-bit MCU only sends **AT commands** over a serial link and uses **none** of its resources for the stack. → [MCU + module](../Arch_MCU_Module.md)
</details>

**E4 — Trade-offs.** A start-up builds 100 prototypes in 3 months with no embedded LoRaWAN expert; a large company plans 1 million units. Which architecture for each, and why?
<details><summary>Answer</summary>

Start-up: **MCU + LoRaWAN module** — lowest **code complexity**, any MCU, pre-certified module; cost and size matter less at 100 units. Large company: **wireless MCU** — **lowest cost, power and footprint**; the engineering effort pays off over volume. → [Comparison](../Architecture_Comparison.md)
</details>

**E5 — Region change.** The same product must ship in Europe (EU868) and the USA (US915). What changes in each block?
<details><summary>Answer</summary>

**User firmware**: nothing. **Stack**: its **region-specific** part (channels, DR, power, dwell time/duty cycle). **Radio**: the transceiver can be **multi-region**, but the **antenna** (and matching) is **region-specific**. → [Building blocks](../Building_Blocks_Stacks.md)
</details>

**E6 — Single vs dual core.** On a single-core wireless MCU, your sensor routine sometimes delays the opening of RX1 and downlinks are missed. Why, and what would a dual-core chip offer?
<details><summary>Answer</summary>

On one core the **application and the stack compete** for CPU time; RX1 must open **1 s ± 20 µs** after the uplink. A dual-core chip runs the **stack and radio on one core** and the **application on the other**, separating timing-critical code. (Alternative: interrupt priorities / RTOS on single core.) → [Wireless MCU](../Arch_Wireless_MCU.md)
</details>

<!-- nav:start -->

---
📍 **9 · Designing an end-device (Ch. 8)** › Practice · sheet 9/9  
⬅️ [Comparing the four](../Architecture_Comparison.md) · 🗺️ [DEV Overview](../DEV_Overview.md)
<!-- nav:end -->
