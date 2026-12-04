# Confirmed & Unconfirmed Frames

*WAN · Book §4.6 · [p.59–63][b59] · 🎯 Core*

> **In one sentence:** Each direction can send **unconfirmed** frames (no acknowledgment, cheapest) or **confirmed** frames (the other side answers with the **ACK flag**); the **MType** field says which, the **FPending** flag announces queued downlinks, and since downlink capacity is scarce, confirmations should be **rare**.

## Four frame types ([p.59–60][b59])

| Direction | Unconfirmed | Confirmed |
|---|---|---|
| **Uplink** (sent by the device) | NS sends **no** acknowledgment — **UnconfirmedDataUp** | NS acknowledges — **ConfirmedDataUp** |
| **Downlink** (received by the device) | device sends **no** acknowledgment — **UnconfirmedDataDown** | device acknowledges — **ConfirmedDataDown** |

A frame can be lost by a **collision** or because the gateway is **out of range**: confirmed frames make the link more reliable.

## Scenarios seen in Actility's Wireless-Logger
**Unconfirmed uplink (§4.6.1 · [p.60][b60])** — Join-Request, Join-Accept, uplinks FCnt = 1, 2, 3, no acknowledgments. No way to know if a frame arrived, but the **most power-efficient** mode. MAC header: **MType = UnconfirmedDataUp**.

**Confirmed uplink (§4.6.2 · [p.60–61][b60])** — each uplink (FCnt = 1, 2) is followed by a downlink (NFCnt = 0, 1) carrying **ACK = 1**. MType = **ConfirmedDataUp**; the acknowledgment is an UnconfirmedDataDown with the **ACK flag**.

**Unconfirmed downlink (§4.6.3 · [p.61–62][b61])** — the server schedules a downlink after uplink FCnt = 1, but in **class A** it must **wait for the next uplink** (FCnt = 2) to send it (NFCnt = 0). MType = **UnconfirmedDataDown**.

**FPending ([p.62][b62])** — downlinks go **one at a time**; when more are queued the server sets **FPending = 1**. The **device decides** whether to speed things up by sending more uplinks.

**Confirmed downlink (§4.6.4 · [p.62–63][b62])** — sent after FCnt = 2 (NFCnt = 0, MType = **ConfirmedDataDown**); the device acknowledges in its **next uplink** (FCnt = 3) with **ACK = 1**.

**Both confirmed (§4.6.5 · [p.63][b63])**

| Frame | Type | Content |
|---|---|---|
| FCnt = 2 | ConfirmedDataUp | uplink data |
| NFCnt = 1 | ConfirmedDataDown | downlink data + **ACK** for FCnt = 2 |
| FCnt = 3 | ConfirmedDataUp | uplink data + **ACK** for NFCnt = 1 |
| NFCnt = 2 | ConfirmedDataDown | no data + **ACK** for FCnt = 3 |

➡️ "A LoRaWAN communication should **limit the downlink** (data acknowledgments) **as much as possible**" ([p.63][b63]).

## ⚠️ Traps
- The ACK is **not a separate frame type**: it is a **flag** in a data frame going the other way.
- A confirmed **downlink** is acknowledged in the **next uplink** — which may come much later in class A.
- In class A even an **unconfirmed** downlink waits for an uplink.

## 🚀 Beyond the book
- MType codes (3 bits of the MHDR): 000 Join-Request · 001 Join-Accept · **010 Unconfirmed Data Up (0x40)** · 011 Unconfirmed Data Down (0x60) · **100 Confirmed Data Up (0x80)** · 101 Confirmed Data Down (0xA0) · 110 RFU / Rejoin-Request (1.1) · 111 Proprietary → [MAC layer](../Frame/MAC_Layer_Fields.md).
- Why downlinks are scarce: a gateway is **half-duplex** (it cannot receive while it transmits, on any channel) and it is bound by the **duty cycle** too. Many confirmed devices can saturate a gateway.
- Without an ACK, a device retransmits its confirmed uplink (up to **NbTrans** times in 1.0.4).

## 🔗 Links
- ← [Classes A, B, C](./Device_Classes.md) · → [MAC commands](./MAC_Commands.md) · [Frame counters](../Security_Activation/Replay_Frame_Counters.md)

<!-- refs:start -->

[b59]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=59 "Book, PDF p.59"
[b60]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=60 "Book, PDF p.60"
[b61]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=61 "Book, PDF p.61"
[b62]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=62 "Book, PDF p.62"
[b63]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=63 "Book, PDF p.63"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › Device classes & downlink · sheet 8/13  
⬅️ [Classes A, B, C](Device_Classes.md) · 🗺️ [WAN Overview](WAN_Overview.md) · ➡️ [MAC commands](MAC_Commands.md)
<!-- nav:end -->
