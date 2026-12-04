# JSON & Base64

*FRAME · Book §6.2 intro, §6.3.1–6.3.3 · [p.82][b82] · [p.86–89][b86] · 🎯 Core · 🧮 verified*

> **In one sentence:** The gateway sends each received frame to the server as **JSON** — name/value pairs with the radio metadata — and writes the binary PHY payload in **Base64**, which packs **6 bits per printable character**: the best compromise between hexadecimal (readable but bulky) and raw bytes (compact but unprintable).

## What the gateway extracts ([p.82][b82], Figure 101 · [p.86][b86])
- From the radio side: the **PHY payload** (in **Base64**) and the **transmission parameters**: channel, SF, bandwidth, CR, RSSI, SNR, Time on Air…
- It sends them in an **IP packet** (TCP/UDP) to the NS, in **JSON** text format.
```json
{ "gw_id": "eui-b827ebfffeae26f5",
  "payload": "…Base64…",
  "lora": { "spreading_factor": 12, "bandwidth": 125, "air_time": 2465792000 },
  "coding_rate": "4/5", "timestamp": "2019-01-20T13:37:46.017Z",
  "rssi": -105, "snr": -16.2, "dev_addr": "0EBC0FD0", "frequency": 867100000 }
```

## JSON in one table (Table 24 · [p.86][b86])

| Value type | Example |
|---|---|
| String | `"coding_rate": "4/5"` |
| Number | `"spreading_factor": 12` |
| Object | `"lora": { "spreading_factor": 12, "air_time": 2465792000 }` |
| Boolean | `"service": true` |

A **name/value pair** like `"gw_id": "eui-b427ebfffeae26f5"`; objects are delimited by **braces { }**.

## Representing binary data ([p.87–88][b87])

| Base | Bits per character | Compactness vs binary | Problem |
|---|---|---|---|
| Binary (2) | 1 | ×1 (50 bytes = 400 chars) | unreadable |
| Hexadecimal (16) | 4 | ×4 | still long |
| **Base64** | **6** | **×6** | — only printable ASCII ✅ |
| Base 256 (ASCII) | 8 | ×8 | many **non-printable** characters (line feed, space, EOF…) → unusable for binary |

Base64 alphabet (Table 25): **A–Z** (0–25), **a–z** (26–51), **0–9** (52–61), **+** (62), **/** (63), padding **=**.

## The Base64 algorithm, worked (§6.3.3 · [p.88][b88])
Encode **0x4869**:
1. Binary: `0100 1000 0110 1001`
2. Groups of **6 bits** (complete the last group with **zeros**): `010010 · 000110 · 100100`
3. Translate: 18 → **S**, 6 → **G**, 36 → **k**
4. Blocks must be a **multiple of 4** (minimum 4) → add **"="** for each missing block
→ **"SGk="**

🧮 **Exercise ([p.89][b89])**: "AA" = 0x41 0x41 → `010000 010100 000100` → **Q U E** + "=" → **"QUE="**.

## ⚠️ Traps
- The zero bits added to finish the last 6-bit group are **not** the "=" padding: "=" stands for **missing 6-bit blocks**.
- Base64 length is always a **multiple of 4**: 14 bytes → **20** characters (`QNMaASYABwAP1obuUHQ=`).
- `air_time` is in **nanoseconds**.

## 🚀 Beyond the book
- Every **3 bytes → 4 characters** (+33 % size) vs hexadecimal's +100 %.
- In the Semtech UDP protocol the same metadata appears with short names: `datr` "SF7BW125", `codr`, `lsnr`, `rssi`, `size`, `data` → [Semtech UDP](../Networks_Servers/Semtech_UDP_Protocol.md).

## 🔗 Links
- ← [PHY layer](./PHY_Layer.md) · → [Decoding an uplink](./Decoding_Walkthrough.md)

<!-- refs:start -->

[b82]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"
[b86]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=86 "Book, PDF p.86"
[b87]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=87 "Book, PDF p.87"
[b88]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=88 "Book, PDF p.88"
[b89]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=89 "Book, PDF p.89"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **6 · The LoRa / LoRaWAN frame (Ch. 6)** › On the IP side · sheet 7/9  
⬅️ [PHY layer](PHY_Layer.md) · 🗺️ [FRAME Overview](FRAME_Overview.md) · ➡️ [Decoding an uplink, field by field](Decoding_Walkthrough.md)
<!-- nav:end -->
