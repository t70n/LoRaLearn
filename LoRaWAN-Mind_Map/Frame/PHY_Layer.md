# PHY Layer (the LoRa physical frame)

*FRAME · Book §6.1.3 · [p.81–82][b81] · 🎯 Core*

> **In one sentence:** Because LoRaWAN needs **no synchronization** between device and gateway, the physical frame is **light**: a **preamble** of 12.25 symbols, an **optional explicit header** (20 bits, sent at CR 4/8) giving the payload size, coding rate and CRC presence, the **PHY payload** (the whole MAC frame) and a 2-byte **CRC**.

## The frame (Figure 94 · [p.82][b82])
```
| Preamble | Header + Header CRC (optional, 20 bits) | PHY Payload (P bytes) | CRC (2 bytes) |
```

| Part | Content |
|---|---|
| **Preamble** | **8 symbols + 4.25 = 12.25 $T_{symbol}$** ([Chirps & symbols](../LoRa_PHY/Symbols_Spreading_Factor.md)) |
| **Header** (optional) | present only in the default **explicit** mode; transmitted with **CR 4/8**; gives the **size of the data**, the **coding rate** of the rest of the frame, and whether a **CRC** is present |
| **PHY payload** | all the information of the **LoRa MAC layer** |
| **CRC** | detects **errors** in the LoRa frame |

## ⚠️ Traps
- **CRC ≠ MIC**: the CRC catches **radio errors** (anyone can compute it); the MIC proves **authenticity** (needs the NwkSKey).
- The header is "optional" at the **PHY** level; LoRaWAN uses the **explicit** (default) mode — **H = 0** in the [ToA formula](../LoRa_PHY/Time_on_Air.md).
- The 4.25 symbols are part of the preamble overhead (2 up-chirps + 2.25 down-chirps on the SDR capture).

## 🚀 Beyond the book
- In LoRaWAN, **uplinks carry the payload CRC**, **downlinks don't** (the MIC is enough and saves airtime); downlinks are also sent with **inverted IQ**.
- **Implicit header** mode (no header, length known in advance) is used for **class B beacons**.
- Gateways report CRC status in the UDP JSON field `"stat"` (1 = CRC OK, −1 = CRC error) → [Semtech UDP protocol](../Networks_Servers/Semtech_UDP_Protocol.md).

## 🔗 Links
- ← [MAC layer fields](./MAC_Layer_Fields.md) · → [JSON & Base64](./JSON_Base64.md)

<!-- refs:start -->

[b81]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=81 "Book, PDF p.81"
[b82]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › Three layers · sheet 6/9  
⬅️ [MAC layer fields](MAC_Layer_Fields.md) · 🗺️ [FRAME Overview](FRAME_Overview.md) · ➡️ [JSON & Base64](JSON_Base64.md)
<!-- nav:end -->
