# Semtech UDP Protocol: PUSH_DATA / PUSH_ACK

*LNS · Book §6.2.1 (2nd) · [p.83–86][b83] · 🎯 Core · 🧮 capture decoded*

> **In one sentence:** Each time the gateway receives radio packets it sends the server a UDP **PUSH_DATA** — `version 0x02 | random token | 0x00 | gateway EUI | JSON {"rxpk":[…]}` — and the server answers with a **PUSH_ACK** — `0x02 | same token | 0x01`; the JSON carries the Base64 PHY payload and its radio metadata.

## The exchange (Figure 97 · [p.84][b84])
```
 Gateway                                        Server
   │ (1–N RF packets received)                    │
   │── PUSH_DATA (token X, GW MAC, JSON payload) ─►│
   │◄──────────── PUSH_ACK (token X) ──────────────│  (server processes packets after the ack)
```
- Specified in **PROTOCOL.TXT** of the GitHub repository **Lora-net/packet_forwarder**; runs **on top of UDP**.
- The book's gateway uses **UDP port 1700** (Wireshark, Figure 98).

## PUSH_DATA format ([p.84][b84])

| Field | Bytes | Function |
|---|---|---|
| [1] | 0 | protocol version = **0x02** |
| [2] | 1–2 | **random token** |
| [3] | 3 | PUSH_DATA identifier = **0x00** |
| [4] | 4–11 | **gateway unique identifier** (MAC address / EUI) |
| [5] | 12–end | **JSON object**, starting with `{` and ending with `}` |

## PUSH_ACK format ([p.86][b86])

| Field | Bytes | Function |
|---|---|---|
| [1] | 0 | protocol version = **0x02** |
| [2] | 1–2 | **same token** as the PUSH_DATA it acknowledges |
| [3] | 3 | PUSH_ACK identifier = **0x01** |

## The captured frame (Figure 99 · [p.85][b85])
`02 | f9 30 | 00 | b8 27 eb ff fe ae 26 f5 | {"rxpk":[{…}]}` → version 2 · token 0xF930 · PUSH_DATA · gateway **B827EBFFFEAE26F5** · JSON:

| JSON field | Value | Meaning |
|---|---|---|
| `tmst` | 3755005819 | gateway's internal **µs counter** at reception |
| `chan` · `rfch` | 2 · 1 | concentrator IF channel · RF chain |
| `freq` | 868.500000 | frequency (MHz) |
| `stat` | 1 | CRC status (**1 = OK**) |
| `modu` | "LORA" | modulation |
| `datr` | "SF7BW125" | data rate (DR5) |
| `codr` | "4/5" | coding rate |
| `lsnr` | 6.5 | **SNR** (dB) |
| `rssi` | −1 | **RSSI** (dBm) — a device right next to the gateway |
| `size` | 18 | PHY payload size (bytes) |
| `data` | "QNMaASYAAQAPpyPZ955+SmY/" | the **PHY payload** in **Base64** |

## ⚠️ Traps
- The **token** links an ack to its PUSH_DATA; it is random, not a counter.
- `lsnr` is the SNR ("LoRa SNR"), not a sensitivity.
- The gateway identifier in bytes 4–11 is the **gateway EUI** (here a Raspberry Pi MAC `b8:27:eb` + `ff:fe` + `ae:26:f5`), not a DevEUI.

## 🚀 Beyond the book
- **Downlink path**: the gateway sends **PULL_DATA (0x02)** keep-alives (answered by **PULL_ACK, 0x04**) — this keeps the **NAT** mapping open so the server can push **PULL_RESP (0x03)** with a `txpk` JSON (the downlink to transmit); the gateway reports with **TX_ACK (0x05)**. That is why a gateway behind NAT works ([Hosting](./Hosting_Connectivity.md)).
- Decoding the `data` field with the keys of §6.3.5 gives FCnt 1, FPort 15 and the text **"Hello"** → [SEC exercises](../Security_Activation/Self_Test/SEC_Exercises.md).

## 🔗 Links
- ← [Packet forwarders](./Packet_Forwarders.md) · → [Hosting & IP reachability](./Hosting_Connectivity.md) · related: [JSON & Base64](../Frame/JSON_Base64.md)

<!-- refs:start -->

[b83]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=83 "Book, PDF p.83"
[b84]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=84 "Book, PDF p.84"
[b85]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=85 "Book, PDF p.85"
[b86]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=86 "Book, PDF p.86"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Getting connected · sheet 6/9  
⬅️ [Packet forwarders](Packet_Forwarders.md) · 🗺️ [LNS Overview](LNS_Overview.md) · ➡️ [Hosting & IP reachability](Hosting_Connectivity.md)
<!-- nav:end -->
