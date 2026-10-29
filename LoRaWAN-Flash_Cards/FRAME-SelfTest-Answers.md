# Subject 6 — Self-Test Answers: The LoRa / LoRaWAN Frame

*Questions: [FRAME-SelfTest-Questions.md](FRAME-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful. Every decode and Base64 value was re-computed.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. Protocol Layers
📖 Review: [FRAME Overview](../LoRaWAN-Mind_Map/Frame/FRAME_Overview.md) · [Protocol layers](../LoRaWAN-Mind_Map/Frame/Protocol_Layers.md)

### FRAME-ST-01
- **LoRa PHY**: the **modulation** that moves data from one point to another.
- **LoRa MAC**: device **authentication**, data **encryption**, **acknowledgment**, **network administration**.
- **Application**: the (raw, encrypted) **user data**, plus optional standard services.

[p.79][b79]

### FRAME-ST-02
**13 bytes**: MHDR **1** + DevAddr **4** + FCtrl **1** + FCnt **2** + FPort **1** + MIC **4** [p.79][b79] — the "13-byte LoRaWAN header" of the Time-on-Air examples [p.29][b29].

---

## 2. Application Layer
📖 Review: [Application layer & FUOTA](../LoRaWAN-Mind_Map/Frame/Application_Layer.md)

### FRAME-ST-03
**Completely free**, as long as it fits the frame's maximum size — even a single byte. It is **encrypted with the AppSKey** before encapsulation [p.80][b80].

### FRAME-ST-04
**Remote multicast setup — 200** · **Fragmented data block transport — 201** · **Clock synchronisation — 202** · **Firmware management — 203** [p.80][b80].

### FRAME-ST-05
**FUOTA** (Firmware Update Over The Air) [p.80][b80]. Firmware images are large and LoRaWAN is slow and duty-cycled: **multicast** sends each fragment **once for many devices**.

---

## 3. MAC Layer
📖 Review: [MAC layer fields](../LoRaWAN-Mind_Map/Frame/MAC_Layer_Fields.md)

### FRAME-ST-06
**MHDR 1 · DevAddr 4 · FCtrl 1 · FCnt 2 · FOpts 0–15 · FPort 1 · FRMPayload N · MIC 4** (bytes) [p.81][b81].

### FRAME-ST-07
The **MHDR** gives the **message type** (Join-Request, Join-Accept, data up/down, confirmed/unconfirmed). **FCtrl** carries the **ADR** and **acknowledgment** bits and the **length of FOpts** [p.81][b81].

### FRAME-ST-08
**FOpts** (Frame Options), **0 to 15 bytes** [p.81][b81].

### FRAME-ST-09
**DR0–DR2: 51 bytes · DR3: 115 bytes · DR4–DR6: 242 bytes** [p.81][b81].

### FRAME-ST-10
**N** is the maximum **FRMPayload** (application data): **51** bytes (DR0–DR2), **115** (DR3), **242** (DR4–DR6) [p.81][b81]. **M** is the whole **MAC payload** (FHDR + FPort + FRMPayload): **M = N + 8** (59 / 123 / 250 bytes) when FOpts is empty.

---

## 4. PHY Layer
📖 Review: [PHY layer](../LoRaWAN-Mind_Map/Frame/PHY_Layer.md)

### FRAME-ST-11
**No synchronization** is needed between the device and the gateway, so the PHY only adds a **preamble**, an optional **header** and a **CRC** around the PHY payload [p.81–82][b81].

### FRAME-ST-12
**8 + 4.25 = 12.25 symbols**. The explicit header (default mode), sent at **CR 4/8**, gives the **data size**, the **coding rate** of the rest of the frame and whether a **CRC** follows [p.82][b82].

### FRAME-ST-13
The **CRC** detects **transmission errors** — anyone can compute it. The **MIC** proves **authenticity and integrity** — it needs the **NwkSKey** [p.82][b82], [p.44–45][b44].

---

## 5. JSON and Base64
📖 Review: [JSON & Base64](../LoRaWAN-Mind_Map/Frame/JSON_Base64.md)

### FRAME-ST-14
The **PHY payload** (often in **Base64**) and the **transmission parameters** (SF, bandwidth, RSSI, SNR, Time on Air…), sent in an **IP packet** in **JSON** text format [p.82][b82].

### FRAME-ST-15
**String** `"coding_rate": "4/5"` · **Number** `"spreading_factor": 12` · **Object** `"lora": { … }` · **Boolean** `"service": true` [p.86][b86].

### FRAME-ST-16
- **Binary**: 1 bit per character — unreadable (50 bytes = 400 characters).
- **Hex**: 4 bits per character — 4 × more compact.
- **Base64**: 6 bits per character — 6 × more compact, **printable ASCII only**.
- **Base 256 (ASCII)**: 8 bits per character, but many characters are **non-printable**.

Base64 is the **best compromise** [p.87–88][b87].

### FRAME-ST-17
`0100 1000 0110 1001` → 6-bit groups `010010 · 000110 · 1001`**`00`** → **S G k** → 3 blocks, one missing → **"SGk="** [p.88][b88].

### FRAME-ST-18
`0x41 0x41` → `010000 · 010100 · 0001`**`00`** → **Q U E** + "=" → **"QUE="** [p.89][b89].

### FRAME-ST-19
The number of 6-bit blocks must be a **multiple of 4**; each **missing block** is written "=" [p.88][b88]. 14 bytes = 112 bits → 19 blocks → padded to **20 characters** (`QNMaASYABwAP1obuUHQ=`).
**Trap:** the zero bits that complete the last block are not the "=" padding.

---

## 6. Decoding an Uplink
📖 Review: [Decoding an uplink](../LoRaWAN-Mind_Map/Frame/Decoding_Walkthrough.md) · [FRAME exercises](../LoRaWAN-Mind_Map/Frame/Self_Test/FRAME_Exercises.md)

### FRAME-ST-20
Timestamp · channel **867.3 MHz** · modulation **LoRa** · CR **4/5** · data rate **SF7 / 125 kHz (DR5)** · Time on Air **46.3 ms** [p.89][b89].

### FRAME-ST-21
MHDR **40** | MACPayload **D31A01260007000FD6** | MIC **86EE5074**; MACPayload = frame header **D31A0126000700** | FPort **0F** | FRMPayload **D6** [p.90][b90].

### FRAME-ST-22
DevAddr **26011AD3**, FCtrl **00** (no ACK, no ADR, no FOpts), FCnt **0007** = 7. Multi-byte fields travel **little-endian** (least significant byte first); tools display them **big-endian** [p.90][b90].

### FRAME-ST-23
Every **header** field — MHDR, DevAddr, FCtrl, FCnt, FPort — and the MIC are readable by anyone; only the **FRMPayload is encrypted** [p.89][b89].

### FRAME-ST-24
**01**. The **Network Server** first checked the **MIC** with the **NwkSKey**, then passed the encrypted payload to the AS [p.90–91][b90].

### FRAME-ST-25
⭐ MHDR = **MType (3 bits) | RFU (3) | Major (2)**. 0x40 → 010 = **Unconfirmed Data Up** · 0x80 → 100 = **Confirmed Data Up** · 0x60 → 011 = **Unconfirmed Data Down** · 0xA0 → 101 = **Confirmed Data Down**.

### FRAME-ST-26
⭐ Uplink FCtrl = **ADR (bit 7) | ADRACKReq (6) | ACK (5) | ClassB (4) | FOptsLen (3–0)**. 0xA0 = 1010 0000 → **ADR = 1, ACK = 1**. 0x83 = 1000 0011 → **ADR = 1, FOptsLen = 3** (3 bytes of MAC commands follow).

### FRAME-ST-27
⭐ **FPort 0**: the FRMPayload contains **only MAC commands** (encrypted with the NwkSKey). **FPort 224**: the LoRaWAN **test protocol** (certification). **1–223** are for applications.

### FRAME-ST-28
⭐ CID **0x03 = LinkADRReq** · `51` → **DR5, TXPower 1** · `FF 00` → ChMask **0x00FF** (channels 0–7, little-endian) · `01` → ChMaskCntl 0, **NbTrans 1** — the "Mac (hex): 0351ff0001" of the book's Figure 80 [p.68][b68].

### FRAME-ST-29
⭐ Downlinks are sent with **inverted IQ** (reversed chirps) and **without the payload CRC**; uplinks use normal chirps and carry the CRC.

---

## 7. Multiple Choice
📖 Review: [FRAME Overview](../LoRaWAN-Mind_Map/Frame/FRAME_Overview.md)

### FRAME-MC-01
**Key:** A T · B T · C F · D T
- **A, B, D — True.** Figure 93 [p.81][b81].
- **C — False.** FOpts is **0 to 15** bytes — often empty.

### FRAME-MC-02
**Key:** A T · B T · C F · D T
- **A, B — True.** [p.87][b87].
- **C — False.** **6 ×** (8 × is base 256) [p.87][b87].
- **D — True.** [p.88][b88].

### FRAME-MC-03
**Key:** A F · B T · C T · D F
- **A — False.** MHDR 0x40 = **Unconfirmed** Data Up [p.90][b90].
- **B, C — True.** FCnt 0007, FPort 0F [p.90][b90].
- **D — False.** `D6` is encrypted; the AppSKey is needed to get **01** [p.91][b91].

<!-- refs:start -->

[b29]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=29 "Book, PDF p.29"
[b44]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=44 "Book, PDF p.44"
[b68]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=68 "Book, PDF p.68"
[b79]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=79 "Book, PDF p.79"
[b80]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=80 "Book, PDF p.80"
[b81]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=81 "Book, PDF p.81"
[b82]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=82 "Book, PDF p.82"
[b86]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=86 "Book, PDF p.86"
[b87]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=87 "Book, PDF p.87"
[b88]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=88 "Book, PDF p.88"
[b89]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=89 "Book, PDF p.89"
[b90]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=90 "Book, PDF p.90"
[b91]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=91 "Book, PDF p.91"

<!-- refs:end -->
