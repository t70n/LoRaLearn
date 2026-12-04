# Application Layer & FUOTA Ports

*FRAME · Book §6.1.1 · [p.80][b80] · 🎯 Core*

> **In one sentence:** The application layer is mostly the **user's own bytes**, in a **free format**, **encrypted with the AppSKey**; the specification also defines **standard application services** on fixed ports — **200 multicast, 201 fragmentation, 202 clock sync, 203 firmware management** — that together enable **FUOTA**.

## User data ([p.80][b80])
- Most of the time = **only the user's data**, encrypted with the **AppSKey** before encapsulation (Figure 92).
- Can be as simple as **a single byte** from a sensor.
- **Organization is completely free**, as long as it fits the frame's **maximum size** ([MAC layer](./MAC_Layer_Fields.md)).
- The LoRa Alliance is working on a scheme to **publish data formats and the matching codecs**.

## Standard application services ([p.80][b80])

| Service | Purpose | Default port |
|---|---|---|
| **Remote multicast setup** | send frames to a **group** of end-devices | **200** |
| **Fragmented data block transport** | send a **fragmented block of data** to one or many devices | **201** |
| **Clock synchronisation** | synchronize the device's **real-time clock** to the network **GPS** clock, **second** accuracy (e.g. synchronous measurements) | **202** |
| **Firmware management** | request/manage the device's **firmware version** | **203** |

All these packages are used for **FUOTA — Firmware Update Over The Air** (details in the authors' "LoRaWAN advanced" book).

## ⚠️ Traps
- FUOTA over LoRaWAN is **slow** (tens of kilobytes at a few hundred bps, duty-cycled) — hence **multicast** (one transmission for many devices) and **fragmentation with redundancy**.

## 🚀 Beyond the book
- The four packages are LoRa Alliance specifications **TS005** (Remote Multicast Setup), **TS004** (Fragmented Data Block Transport), **TS003** (Application Layer Clock Synchronization), **TS006** (Firmware Management Protocol).
- **FPort map**: **0** = MAC commands only · **1–223** = application · **224** = LoRaWAN test protocol (certification) · 225–255 reserved.
- Codecs: the **Payload Codec API (TS013)** and community **device repositories** (e.g. TTN's) let servers decode payloads into JSON automatically.

## 🔗 Links
- ← [Protocol layers](./Protocol_Layers.md) · → [MAC layer fields](./MAC_Layer_Fields.md) · related: [Classes B/C for multicast](../LoRaWAN_MAC/Device_Classes.md)

<!-- refs:start -->

[b80]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=80 "Book, PDF p.80"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › Three layers · sheet 4/9  
⬅️ [Protocol layers & encapsulation](Protocol_Layers.md) · 🗺️ [FRAME Overview](FRAME_Overview.md) · ➡️ [MAC layer fields](MAC_Layer_Fields.md)
<!-- nav:end -->
