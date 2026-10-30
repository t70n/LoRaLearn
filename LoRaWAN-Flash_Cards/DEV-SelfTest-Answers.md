# Subject 9 — Self-Test Answers: Designing an End-Device

*Questions: [DEV-SelfTest-Questions.md](DEV-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. Building Blocks
📖 Review: [Building blocks & stacks](../LoRaWAN-Mind_Map/End_Device/Building_Blocks_Stacks.md) · [DEV Overview](../LoRaWAN-Mind_Map/End_Device/DEV_Overview.md)

### DEV-ST-01
**Application firmware**: the product's purpose (sensors, sleep, user interface). **LoRaWAN stack**: the protocol (join, frames, keys, timing). **Radio**: turning bits into a LoRa signal and back.

### DEV-ST-02
The protocol has **strict timing, security and regional rules**. A stack that is already tested and proven saves months of work, and avoids subtle bugs that could harm the network or fail certification.

### DEV-ST-03
The receiver must open **within a very narrow time window** after the uplink. If it's late, the device misses its downlink: the protocol's whole design relies on that window.

### DEV-ST-04
Regional details (channels, data rates, power limits) belong to the **stack's regional layer** and the antenna. The application just says "send these bytes".

### DEV-ST-05
(a) **Application** · (b) **Stack** · (c) **Radio** · (d) **Application** · (e) **Stack**.

### DEV-ST-06
**Application**: nothing. **Stack**: the regional configuration (channels, data rates, power, airtime rules). **Radio**: a multi-band chip can stay, but the **antenna and matching** are tuned to the frequency, so they change.

---

## 2. Dividing the Hardware
📖 Review: [MCU + transceiver](../LoRaWAN-Mind_Map/End_Device/Arch_MCU_Transceiver.md) · [Standalone module](../LoRaWAN-Mind_Map/End_Device/Arch_Standalone_Module.md) · [MCU + LoRaWAN module](../LoRaWAN-Mind_Map/End_Device/Arch_MCU_Module.md) · [Wireless MCU](../LoRaWAN-Mind_Map/End_Device/Arch_Wireless_MCU.md)

### DEV-ST-07
A **transceiver** is only the radio: it needs a microcontroller and a stack to do anything useful. A **LoRaWAN module** already contains the radio and a microcontroller, and possibly the stack, ready to use.

### DEV-ST-08
Both **share the same CPU and memory**. A long-running sensor task can delay the stack and make it miss a receive window, so you need careful scheduling, and more expertise.

### DEV-ST-09
**Simplicity**: the protocol is hidden, so any small microcontroller can use it. The cost is **two processors**, meaning more price, board space and energy, and less control over the stack.

### DEV-ST-10
The whole protocol, including encryption, runs **in the module**. The host only sends short commands, so it needs almost no resources.

### DEV-ST-11
**Fewer parts**: lower cost, smaller board, lower power, and no chip-to-chip bus to route. You still have to integrate a stack and share resources with it.

### DEV-ST-12
**Where the stack and your application run.** With your code inside, there's one processor, with more efficiency and more complexity. With the factory firmware, there are two processors, simple to program, but costlier.

### DEV-ST-13
Radio design and certification are **expensive and risky**. A certified module with a matched antenna path shortens development, which pays off at low volumes.

### DEV-ST-14
A **microcontroller + LoRaWAN module**: lowest code complexity and a proven radio; the higher unit cost hardly matters at 100 units.

### DEV-ST-15
A **wireless microcontroller**: lowest parts cost, power and footprint. The higher engineering effort is repaid across the volume.

### DEV-ST-16
Keep the board and add a **LoRaWAN module** controlled by text commands over a serial port. Nothing else fits such a short timeline.

### DEV-ST-17
If both sleep deeply, the **sleep currents** add up but stay tiny, and transmit energy dominates. Two processors matter when the sleep current is poorly controlled, or when the host must stay awake for long serial exchanges.

### DEV-ST-18
On one core: make the stack's timing **higher priority**, and split long tasks into shorter ones. A **dual-core** chip gives the stack and radio a core of their own, so the application can no longer disturb them.

### DEV-ST-19
In **protected storage**, ideally a **secure element** or a chip with hardware key protection, so firmware bugs or physical attacks can't read it. So you may need extra hardware, or a chip that integrates it.

### DEV-ST-20
At **1,000 units**, the one-off engineering and certification dominate, so the module wins. At **1,000,000**, each cent per unit outweighs those one-off costs, so the integrated chip wins. The right answer depends on **volume**.

---

## 3. Multiple Choice
📖 Review: [Comparing the four](../LoRaWAN-Mind_Map/End_Device/Architecture_Comparison.md) · [DEV exercises](../LoRaWAN-Mind_Map/End_Device/Self_Test/DEV_Exercises.md)

### DEV-MC-01
**Key:** A F · B T · C T · D F
- **A — False.** It needs a microcontroller running a stack.
- **B, C — True.**
- **D — False.** The stack's regional layer and the antenna are.

### DEV-MC-02
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** It depends on how well each one sleeps.

### DEV-MC-03
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** Every LoRaWAN device needs one.
