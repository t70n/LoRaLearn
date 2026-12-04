# ABP — Activation By Personalization

*SEC · Book §4.4–4.4.1, §5.2.3 · [p.49–50][b49] · [p.78][b78] · 🎯 Core*

> **In one sentence:** In ABP the three essentials — **DevAddr, NwkSKey, AppSKey** — are **written into the device and into the LoRaWAN server beforehand**, so the device can talk **immediately**: the simplest method, ideal for prototypes, but with **keys that never change**.

## The three essentials ([p.49][b49])

| Element | Role |
|---|---|
| **DevAddr** | identifies the device in the network (32 bits) |
| **NwkSKey** | authentication (MIC) with the NS |
| **AppSKey** | encryption with the AS |

Two ways to provide them: **ABP** or **OTAA** ([OTAA](./OTAA_Join.md)).

## How ABP works ([p.49–50][b49])
- **Static** DevAddr, NwkSKey and AppSKey are stored **in the end-device**.
- The **same** values are stored **in the LoRaWAN server** (one set per device — Figure 45).
- "All the information needed for communication is **already known** by the end-device, the Network Server and the Application Server."
- **As soon as the device is configured, it can send and receive** — no join.
- The simplest method → used to **test a prototype** and set up a first LoRaWAN link.

## Registering an ABP device ([p.78][b78])
1. **Generate a DevAddr** and program it into the device.
2. **Generate a NwkSKey** and program it.
3. **Generate an AppSKey** and program it.
(The **DevEUI** is still entered: ABP doesn't need it on air, but the NS uses it to **identify** registered devices.)

## Limits (details in [ABP vs OTAA](./ABP_vs_OTAA.md))
- Session keys stored **forever** → more exposure to theft and brute force.
- **Changing provider** = copying every DevAddr and key — insecure.
- **No Join-Accept** → no DLSettings, RXDelay, CFList: only the **3 mandatory channels** unless added by firmware or MAC commands.
- Frame counters restart at 0 after a reset → replay protection issue ([Replay attacks](./Replay_Frame_Counters.md)).

## ⚠️ Traps
- "ABP is less secure" does **not** mean unencrypted: frames are still encrypted and authenticated.
- ABP devices must store **FCnt in non-volatile memory** (mandatory in recent versions).

## 🚀 Beyond the book
- The DevAddr must fall inside the **network's address block** (derived from its NetID): TTN addresses start with **0x26 / 0x27** — like the book's **26011AD3**.
- Many networks discourage ABP in production; LoRaWAN 1.0.4 requires ABP devices to **never reset** their frame counters.

## 🔗 Links
- ← [End-to-end security](./End_to_End_Security.md) · → [OTAA — the Join procedure](./OTAA_Join.md)

<!-- refs:start -->

[b49]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=49 "Book, PDF p.49"
[b78]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=78 "Book, PDF p.78"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › Activation · sheet 5/9  
⬅️ [End-to-end security](End_to_End_Security.md) · 🗺️ [SEC Overview](SEC_Overview.md) · ➡️ [OTAA](OTAA_Join.md)
<!-- nav:end -->
