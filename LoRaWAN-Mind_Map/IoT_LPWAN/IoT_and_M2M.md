# IoT, M2M & the IoT End-Device

*IOT · Book Ch. 1 intro, §1.1.1 · [p.10–11][b10] · 🎯 Core*

> **In one sentence:** The IoT is **M2M widened to everyday uses**; its devices are **embedded systems that are low on power, computing, size and price**, and that **send data over a wireless network**.

## From M2M to IoT ([p.10][b10])

| | **M2M (Machine-to-Machine)** | **IoT (Internet of Things)** |
|---|---|---|
| What | wired/wireless technologies for **automatic exchange between systems, without human intervention** | the **same idea, wider**: devices also come from **common public usage** |
| Where | historically **industry** | industry **+ consumer** ("smart" building, city, healthcare…) |

- The market keeps growing → new players at **every stage**: **hardware devices**, **connectivity coverage**, **cloud services** (storage, visualization platforms).
- Marketing promises "smart everything", but making things smart is **not easy** and **many protocols** exist → the book focuses on one: **LoRaWAN**.

## The four characteristics of an IoT embedded system (Figure 1 · [p.10][b10])
Electronic systems are characterized by **power consumption, computing power, size and price**. Compared with other electronic systems, an IoT device has:

| Characteristic | IoT device |
|---|---|
| Power consumption | **low** (battery, years of autonomy) |
| Computing power | **low** (microcontroller) |
| Size | **small** |
| Price | **low** |

➕ **A fifth feature** ([p.11][b11]): the ability to **communicate data over a wireless network**. The choice of protocol depends on the **range**, the **bandwidth** and the **power consumption** required → [Range × bandwidth × power](./Wireless_Protocols_LPWAN.md).

## ⚠️ Traps
- IoT is **not a new technology** but a **wider use** of M2M.
- "Low power" is the **defining** constraint: it drives the choice of protocol, of modulation parameters (SF, power) and of device class later in the book.

## 🔗 Links
- → [Range × bandwidth × power: LPWAN](./Wireless_Protocols_LPWAN.md) · later: [End-device building blocks](../End_Device/Building_Blocks_Stacks.md) · [Energy consumption](../LoRa_PHY/Energy_Consumption.md)

<!-- refs:start -->

[b10]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=10 "Book, PDF p.10"
[b11]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=11 "Book, PDF p.11"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › The IoT device · sheet 3/8  
⬅️ [IOT Glossary](IOT_Glossary.md) · 🗺️ [IOT Overview](IOT_Overview.md) · ➡️ [Range × bandwidth × power: where LPWAN sits](Wireless_Protocols_LPWAN.md)
<!-- nav:end -->
