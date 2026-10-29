# Subject 4 — Self-Test Answers: LoRaWAN Architecture & MAC

*Questions: [WAN-SelfTest-Questions.md](WAN-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. The Standard and Its Documents
📖 Review: [WAN Overview](../LoRaWAN-Mind_Map/LoRaWAN_MAC/WAN_Overview.md) · [Alliance & versions](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Alliance_Versions.md) · [Regional Parameters](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Regional_Parameters.md) · [LoRa vs LoRaWAN](../LoRaWAN-Mind_Map/LoRaWAN_MAC/LoRa_vs_LoRaWAN.md)

### WAN-ST-01
A **non-profit organization founded in 2015** that develops the **LoRaWAN technology and ecosystem** and specifies the standard; any organization can apply to join [p.37][b37].

### WAN-ST-02
**1.0.0** (Jan 2015) · **1.0.1** (Feb 2016) · **1.0.2** (Jul 2016) · **1.1** (Oct 2017) · **1.0.3** (Jul 2018) · **1.0.4** (Oct 2020) [p.37][b37].
**Trap:** 1.1 is **older** than 1.0.3 and 1.0.4.

### WAN-ST-03
**1.0.2** (July 2016) moved the physical layer into the separate **Regional Parameters** document — the first stable release. **1.0.4** (October 2020) is the last 1.0.x [p.37][b37].

### WAN-ST-04
1.1 improved **security and roaming**: new **root and session keys**, new **frame counters**, new **MAC commands**, **JoinEUI** replacing AppEUI. It came early but was **not yet adopted by the industry**, so the book follows **1.0.x** [p.37][b37].

### WAN-ST-05
- **Specification**: device **classes**, **message and frame formats**, **MAC commands**, **activation** (ABP, OTAA).
- **Regional Parameters**: per region (EU868, EU433, US915…) — **channel frequencies, data rates, output power, maximum payload size**.

[p.38][b38]

### WAN-ST-06
So that **regions can be added or modified without impacting** the protocol specification [p.38][b38].

### WAN-ST-07
**LoRa** = the **modulation** (CSS) and the **physical frame** between two radios. **LoRaWAN** = the **network architecture** (device, gateways, servers) and a **frame format** that lets a device **securely** send data to a server [p.38][b38].

---

## 2. Network Architecture
📖 Review: [Network architecture](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Network_Architecture.md)

### WAN-ST-08
**End-devices → gateways → Network Server → Application Server → IoT platform → user** [p.39][b39]. The last two are "a classic web service", outside LoRaWAN.

### WAN-ST-09
**No.** **All gateways in its coverage area** receive its messages and forward them [p.39][b39]; the NS then removes the duplicates.

### WAN-ST-10
It **listens to all channels and all SFs at the same time** and forwards each received frame over the Internet (Wi-Fi, 3G/4G/5G, Ethernet, LTE-M backhaul) to the **NS configured in it**. It has a unique **64-bit EUI** used to register it [p.40][b40].

### WAN-ST-11
(1) **Remove duplicate packets** (several gateways forward the same frame); (2) **authenticate** each frame with the **NwkSKey** (authentication, not encryption) — drop it if it fails, forward it to the AS otherwise [p.40–41][b40].

### WAN-ST-12
**Network Server + Application Server**. It is **not** defined by the LoRa Alliance: the book uses it to combine authentication (NS) and encryption (AS) [p.42][b42].

### WAN-ST-13
A **connector** to the AS (HTTP or MQTT; HTTPS/MQTTS in production) · a **database** · a **dashboard** (web page or mobile app) [p.41–42][b41].

---

## 3. Device Classes and Downlink
📖 Review: [Classes A, B, C](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Device_Classes.md)

### WAN-ST-14
**RX1** opens **1 s ± 20 µs** after the end of the uplink, on the **same channel, SF and bandwidth** as the uplink. **RX2** opens at **2 s ± 20 µs**, with **configurable but static** channel, SF and bandwidth. Both delays can be changed by the NS configuration [p.46][b46].

### WAN-ST-15
**No** — RX1 **or** RX2, not both. If a frame for the device arrives in RX1, **RX2 is not opened** [p.46][b46].

### WAN-ST-16
Class B adds **receive windows at scheduled times**, synchronized by **beacons** that gateways transmit regularly → reachable **without transmitting**, at a higher consumption. Fully specified since **1.0.3** [p.47][b47].

### WAN-ST-17
Receive windows **constantly open** between two uplinks, using the **RX2 parameters** (RX1 still behaves as in class A). **Always reachable**, **most energy-consuming** [p.47–48][b47].

### WAN-ST-18
B and C **keep RX1 and RX2** after each uplink, so they are class A plus extra windows. **All devices start and join as class A**, then may switch if their firmware supports it [p.46–48][b46].

### WAN-ST-19
The gateway that **received the last uplink**; if several did, the NS picks the best **RSSI**. A device that has **never transmitted** cannot be reached, whatever its class [p.49][b49].

---

## 4. Frame Types
📖 Review: [Confirmed & unconfirmed frames](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Confirmed_Frames.md)

### WAN-ST-20
**UnconfirmedDataUp · ConfirmedDataUp · UnconfirmedDataDown · ConfirmedDataDown** (in the MAC header's MType field) [p.60–63][b60].

### WAN-ST-21
Confirmed **uplink**: the NS sends a **downlink with the ACK flag** right after it. Confirmed **downlink**: the device sets the **ACK flag in its next uplink** [p.61–63][b61].

### WAN-ST-22
A downlink flag telling the device that **more downlinks are queued** on the server (only one is sent at a time). The **device decides** whether to send extra uplinks to fetch them faster [p.62][b62].

### WAN-ST-23
At the **next uplink** (FCnt = 2): in class A a downlink can only follow an uplink, so it leaves in that uplink's RX1/RX2 [p.61][b61].

### WAN-ST-24
LoRaWAN **downlink capabilities are limited**, so acknowledgments and downlinks should be kept to a minimum [p.63][b63]. ⭐ Physically, a gateway that transmits **cannot receive** on any channel, and it is bound by the **duty cycle** too.

---

## 5. MAC Commands
📖 Review: [MAC commands](../LoRaWAN-Mind_Map/LoRaWAN_MAC/MAC_Commands.md)

### WAN-ST-25
**Network-administration** messages exchanged between the **Network Server** and the **device's LoRaWAN stack**, each with a **CID**. The **Application Server** and the device's **user application** must never see them [p.63–64][b63].

### WAN-ST-26
- **LinkCheckReq** (device): validate connectivity; the answer gives the link **margin**.
- **LinkADRReq** (NS): change **DR, TX power, redundancy, channel mask**.
- **DevStatusReq** (NS): ask the device's status → **battery** and **radio status**.
- **DeviceTimeReq** (device): ask for the current **GPS time**.

[p.64][b64]

---

## 6. Data Rate, ADR, Channels and Power
📖 Review: [Data Rate & ADR](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Data_Rates_ADR.md) · [Channels](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Channels_Frequency_Plans.md) · [Power, SF & range](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Power_Range_Tradeoff.md)

### WAN-ST-27
**DR0** SF12 · **DR1** SF11 · **DR2** SF10 · **DR3** SF9 · **DR4** SF8 · **DR5** SF7 — all at 125 kHz — and **DR6** SF7 at **250 kHz** [p.65][b65].
**Trap:** DR goes **up** when SF goes **down**.

### WAN-ST-28
The **Network Server**. It compares the **RSSI** with the sensitivity + margin and the **SNR** with the minimum SNR + margin, and estimates **packet loss** from frame-counter gaps, **averaged over several uplinks**. The algorithm is **not defined by the specification**: each NS has its own [p.65][b65].

### WAN-ST-29
0x51 → **DR5 = SF7** (high nibble) and **TXPower index 1** (low nibble); ChMask 0x00FF → **channels 0–7** enabled; **NbTrans 1** → one transmission per uplink. Status 0x07 → **channel mask, data rate and power all accepted**; the next uplink is at SF7 [p.67–68][b67].

### WAN-ST-30
LinkADRReq must **ride on a downlink**; with no downlink, no optimization. After a long silence the device sets **ADRAckReq** to force an answer. If still nothing arrives, it considers the link **lost** and **increases SF / PT** until it reconnects [p.68–69][b68].

### WAN-ST-31
The number of times **each unconfirmed uplink is transmitted**, set by the NS in LinkADRReq [p.69][b69].

### WAN-ST-32
**868.1, 868.3, 868.5 MHz** (DR0–DR5, up and down). Networks add **867.1, 867.3, 867.5, 867.7, 867.9 MHz** and the downlink channel **869.525 MHz** [p.70][b70].

### WAN-ST-33
OTAA: the **CFList** of the Join-Accept carries **channels 3 to 7** (8 channels max) [p.58][b58]. ABP: only the **3 mandatory** channels, unless the others are **stored in the firmware** [p.70][b70] (or added by NewChannelReq).

### WAN-ST-34
**867.1, 867.3 and 867.9 MHz** (DR0–DR5), so that another operator's gateways can receive a roaming device [p.70][b70].

### WAN-ST-35
ToA falls from **1,155 ms to 46 ms** (÷ ≈ 25), but the sensitivity goes from **−137 to −123 dBm** (14 dB less) → shorter range [p.71][b71].

### WAN-ST-36
⭐ Beacons every **128 s**; ping slots every **$2^k$ s** (k = 0…7, i.e. 1 s to 128 s), negotiated with **PingSlotInfoReq**; EU868 beacons on **869.525 MHz at DR3** (SF9).

### WAN-ST-37
⭐ Regional Parameters default: **869.525 MHz, DR0 (SF12)**. **TTN uses DR3 (SF9)**. An OTAA device learns it from **DLSettings** in the Join-Accept (or the NS sends **RXParamSetupReq**).

### WAN-ST-38
⭐ The device counts uplinks without any downlink. At **ADR_ACK_LIMIT = 64** it sets **ADRAckReq**; after **ADR_ACK_DELAY = 32** more without an answer it first raises TX power to the maximum, then **lowers the DR one step every 32 uplinks**, and finally re-enables the default channels.

### WAN-ST-39
⭐ (1) A gateway is **half-duplex**: while it transmits a downlink it **cannot receive any uplink** on any channel. (2) Its transmissions are bound by the **duty cycle** too (even the 10 % RX2 sub-band). Each confirmed uplink costs one of these scarce downlinks.

---

## 7. Scenarios
📖 Review: [Classes A, B, C](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Device_Classes.md) · [Confirmed frames](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Confirmed_Frames.md) · [MAC layer fields](../LoRaWAN-Mind_Map/Frame/MAC_Layer_Fields.md) · [WAN exercises](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Self_Test/WAN_Exercises.md)

### WAN-ST-40
**RX1 at t = 1 s** (± 20 µs) on **868.3 MHz, SF10, 125 kHz** — the uplink's settings. **RX2 at t = 2 s** on the **fixed** RX2 settings: 869.525 MHz at the network's RX2 data rate [p.46][b46], [p.70][b70].

### WAN-ST-41
(a) **Class A** — lowest power, rare downlinks · (b) **Class C** — always listening, mains power · (c) **Class B** — beacon-scheduled slots: reachable regularly without transmitting, cheaper than C [p.45–49][b45].

### WAN-ST-42
NFCnt=1's ACK confirms **FCnt=2**; FCnt=3's ACK confirms **NFCnt=1**; the empty NFCnt=2 exists only to confirm **FCnt=3** [p.63][b63]. Four frames for two exchanges: **keep confirmed traffic rare**.

### WAN-ST-43
**No**: the maximum at DR0 is **51 bytes** [p.81][b81]. Options: move to **DR3 (115 B)** or **DR4+ (242 B)** if the link margin allows, **split** the data over two frames, or **pack/compress** it.

---

## 8. Multiple Choice
📖 Review: [WAN Overview](../LoRaWAN-Mind_Map/LoRaWAN_MAC/WAN_Overview.md)

### WAN-MC-01
**Key:** A T · B F · C F · D T
- **A — True.** 1 s ± 20 µs [p.46][b46].
- **B — False.** RX2 uses **fixed** parameters; **RX1** reuses the uplink's.
- **C — False.** One or the other [p.46][b46].
- **D — True.** [p.46][b46].

### WAN-MC-02
**Key:** A T · B T · C F · D T
- **A, B — True.** Table 15 [p.64][b64].
- **C — False.** The AS **never** receives MAC commands [p.63][b63].
- **D — True.** Piggybacking [p.66][b66].

### WAN-MC-03
**Key:** A F · B T · C F · D T
- **A — False.** The **NS** decides; the device only enables ADR [p.65–66][b65].
- **B — True.** Table 16 [p.65][b65].
- **C — False.** Each NS has its own algorithm [p.65][b65].
- **D — True.** [p.68][b68].

### WAN-MC-04
**Key:** A F · B T · C T · D F
- **A — False.** Gateways forward frames as received; the **AS** decrypts [p.41][b41].
- **B — True.** [p.40][b40].
- **C — True.** [p.40][b40].
- **D — False.** The IoT platform is a classic web service, outside LoRaWAN [p.39][b39].

<!-- refs:start -->

[b37]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=37 "Book, PDF p.37"
[b38]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=38 "Book, PDF p.38"
[b39]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=39 "Book, PDF p.39"
[b40]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=40 "Book, PDF p.40"
[b41]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=41 "Book, PDF p.41"
[b42]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=42 "Book, PDF p.42"
[b45]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=45 "Book, PDF p.45"
[b46]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=46 "Book, PDF p.46"
[b47]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=47 "Book, PDF p.47"
[b49]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=49 "Book, PDF p.49"
[b58]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=58 "Book, PDF p.58"
[b60]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=60 "Book, PDF p.60"
[b61]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=61 "Book, PDF p.61"
[b62]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=62 "Book, PDF p.62"
[b63]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=63 "Book, PDF p.63"
[b64]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=64 "Book, PDF p.64"
[b65]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=65 "Book, PDF p.65"
[b66]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=66 "Book, PDF p.66"
[b67]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=67 "Book, PDF p.67"
[b68]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=68 "Book, PDF p.68"
[b69]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=69 "Book, PDF p.69"
[b70]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=70 "Book, PDF p.70"
[b71]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"
[b81]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=81 "Book, PDF p.81"

<!-- refs:end -->
