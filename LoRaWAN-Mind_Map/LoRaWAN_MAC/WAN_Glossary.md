# WAN Glossary — LoRaWAN architecture & MAC

*Every term of Book Ch. 4 (§4.1–4.3, §4.6–4.8), compact. Security terms → [SEC Glossary](../Security_Activation/SEC_Glossary.md).*

## 1 · Standard — [§4.1 p.37–38][b37]
- **LoRa Alliance** — non-profit organization (2015) that develops LoRaWAN and its ecosystem; any organization can join.
- **LoRaWAN specification** — end-device classes, message and frame formats, MAC commands, activation (ABP, OTAA).
- **Versions** — 1.0.0 (Jan 2015) · 1.0.1 (Feb 2016) · 1.0.2 (Jul 2016, first stable) · **1.1** (Oct 2017) · 1.0.3 (Jul 2018) · **1.0.4** (Oct 2020, last 1.0.x). The book covers **1.0.x**.
- **Regional Parameters** — companion document (separate since 1.0.2): channel frequencies, data rates, output power, maximum payload size **per region** (EU868, EU433, US915…).
- **LoRa** — the modulation (CSS) and the physical frame between a transmitter and a receiver.
- **LoRaWAN** — the network architecture and the secure MAC frame from end-device to server.

## 2 · Architecture — [§4.2 p.38–42][b38]
- **End-device** — low-power IoT system with a LoRa transceiver; heard by **all gateways in range**.
- **Gateway** — listens to **all channels and SFs at once**; forwards frames over IP (Wi-Fi, 3G/4G/5G, Ethernet, LTE-M backhaul) to its configured NS; unique **64-bit EUI**.
- **Network Server (NS)** — removes **duplicates**, **authenticates** frames (MIC, NwkSKey), forwards them to the AS; drops failed frames.
- **Application Server (AS)** — **decrypts** user data (AppSKey).
- **IoT platform** — user interface: **connector** (HTTP/MQTT), **database**, **dashboard**.
- **LoRaWAN server** — book term for **NS + AS** (not defined by the LoRa Alliance).
- **Uplink / downlink** — device → server / server → device.

## 3 · Classes — [§4.3 p.45–49][b45]
- **Class A (All)** — every device; uplink followed by **RX1** and **RX2**; minimal power.
- **RX1** — opens **1 s ± 20 µs** after the uplink; same **channel, SF, BW** as the uplink.
- **RX2** — opens **2 s ± 20 µs** after the uplink; **configurable but static** channel/SF/BW.
- **Receive window duration** — at least long enough to detect a **preamble**; stays open until the end of a detected frame.
- **Class B (Beacon)** — class A + **scheduled receive slots** synchronized by **gateway beacons**; full spec since **1.0.3**.
- **Class C (Continuous)** — class A + receiver **always on** between uplinks (RX2 parameters).
- **Downlink gateway** — the gateway that received the **last uplink** (best RSSI if several).

## 4 · Frames — [§4.6 p.59–63][b59]
- **Unconfirmed** — no acknowledgment; most power-efficient.
- **Confirmed** — the receiver acknowledges (ACK flag in the next frame in the other direction).
- **MType** — MAC-header field: UnconfirmedDataUp, ConfirmedDataUp, UnconfirmedDataDown, ConfirmedDataDown (+ Join-Request, Join-Accept).
- **ACK flag** — set in the frame that acknowledges a confirmed frame.
- **FPending** — downlink flag: more downlinks are **queued** on the server.
- **FCnt / NFCnt** — uplink / downlink frame counters as shown in the logs.
- **Piggybacking** — carrying a command or acknowledgment inside a data frame.

## 5 · MAC commands — [§4.7 p.63–64][b63]
- **MAC command** — network-administration message between NS and device; part of the stack; never seen by the AS or the device application.
- **CID** — Command IDentifier (0x02 LinkCheck · 0x03 LinkADR · 0x04 DutyCycle · 0x05 RXParamSetup · 0x06 DevStatus · 0x07 NewChannel · 0x08 RXTimingSetup · 0x09 TXParamSetup · 0x0A DlChannel · 0x0D DeviceTime).

## 6 · Data rate, channels, power — [§4.8 p.65–71][b65]
- **DR (Data Rate)** — a (SF, BW) pair: DR0 = SF12/125 … DR5 = SF7/125, DR6 = SF7/250 kHz.
- **ADR (Adaptive Data Rate)** — the **NS** computes the best SF/PT from averaged **RSSI, SNR, packet loss**; needs the device's **ADR flag**.
- **LinkADRReq / LinkADRAns** — ADR request (DR, TX power, channel mask, NbTrans) and its acknowledgment; **piggybacked** in a downlink.
- **ADRAckReq** — device bit asking the NS to answer when it has heard nothing for a long time.
- **NbTrans** — number of transmissions of each unconfirmed uplink.
- **Mandatory channels (EU868)** — **868.1, 868.3, 868.5 MHz**, DR0–DR5, uplink and downlink.
- **CFList** — Join-Accept field adding **channels 3–7** (max 8 channels).
- **RX2 channel** — **869.525 MHz** (downlink).
- **Roaming frequency plan** — channels the LoRa Alliance recommends sharing between operators: **867.1, 867.3, 867.9 MHz**.
- **Power–range trade-off** — lower PT or lower SF saves energy but reduces range.

<!-- refs:start -->

[b37]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=37 "Book, PDF p.37"
[b38]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=38 "Book, PDF p.38"
[b45]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=45 "Book, PDF p.45"
[b59]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=59 "Book, PDF p.59"
[b63]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=63 "Book, PDF p.63"
[b65]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=65 "Book, PDF p.65"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **4 · LoRaWAN architecture & MAC (Ch. 4)** › 📖 Study guide · sheet 2/13  
⬅️ [WAN Overview](WAN_Overview.md) · ➡️ [LoRa Alliance & protocol versions](Alliance_Versions.md)
<!-- nav:end -->
