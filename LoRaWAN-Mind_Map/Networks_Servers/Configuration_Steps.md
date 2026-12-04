# The 4 Configuration Steps

*LNS · Book §5.2 · [p.76–78][b76] · 🎯 Core*

> **In one sentence:** Whatever the network type, getting a device online always takes **four steps** — **configure the gateway** (packet forwarder, NS address, channels), **register the gateway**, **register the device** (DevEUI, version, class, plan, ABP or OTAA values) and **configure the device** with exactly the same values.

## Is the infrastructure ready? ([p.76][b76])

| Network | Prerequisite |
|---|---|
| **Public** | nothing to do |
| **Hybrid** | gateways connected to the Internet + subscription to a cloud LNS |
| **Private** | gateways connected + your **own LNS** set up ([Ch. 9: ChirpStack](./ChirpStack.md)) |

## Step 1 — Gateway configuration ([p.76–77][b76])
Many models (indoor, outdoor, prototyping…), always three things to set:
1. the **type of Packet Forwarder** (the gateway ↔ NS protocol — [Packet forwarders](./Packet_Forwarders.md));
2. the **IP address of the Network Server** (and the **TCP/UDP ports**);
3. the **channel list and associated Data Rates** — the gateway only listens to the channels and DRs configured (TTN v3: 8 multi-SF channels 867.1–868.5 MHz + 868.3 MHz SF7/250 kHz, Figure 88).
- If the PF is **provided by your LNS provider**, address and port are already inside and the channel plan is often exchanged at connection → just **install the PF**. Example: **Actility** requires its **LRR** (Long Range Relay) PF; when registering a **Kerlink iBTS compact**, Actility offers a gateway image with LRR pre-configured (Figure 89).
- The "Semtech UDP Packet Forwarder" is the most famous but **least secure**, **deprecated** for deployment.

## Step 2 — Gateway registration ([p.77][b77])
Lets the gateway send data to the NS. Enter: **name** · **ID** (gateway EUI) · **region** (frequency band) · **location** (optional). The gateway then appears in a list where you can watch its **traffic** for debugging.

## Step 3 — Device registration ([p.77–78][b77])
- **DevEUI** — always needed, even in ABP (the NS uses it to **identify** registered devices); often fixed in firmware.
- Devices of one use case are grouped in an **application** → common settings for a fleet: a **script to decode** payloads into JSON, a **connection** pushing data to an IoT platform.
- Information required: **name** · **LoRaWAN version** (1.0.0 … — if unsure for a basic test, **1.0.0** is safe) · **device class** (A, B, C) · **Regional Parameters version** · **frequency plan** (EU868, US915…) · **activation mode** (ABP or OTAA).
- **ABP**: generate and program **DevAddr**, **NwkSKey**, **AppSKey**.
- **OTAA**: **AppEUI/JoinEUI** (from the manufacturer; otherwise no Join Server → **00 00 00 00 00 00 00 00**) and **AppKey** (from the manufacturer, or generate one).

## Step 4 — Device configuration ([p.78][b78])
- **All information stored in the LNS must be identical** to the information in the device.
- **Pre-provisioned** device → nothing to do. **Programmable** device with keys generated in the LNS → program them.

## ⚠️ Traps
- Gateway **ID** = the gateway's **EUI**, not the DevEUI of a device.
- A wrong **frequency plan** or **LoRaWAN version** is the classic cause of "join never succeeds".
- In a **public** network, steps 1–2 are the operator's job.

## 🔗 Links
- ← [Network types](./Network_Types.md) · → [Packet forwarders](./Packet_Forwarders.md) · related: [ABP](../Security_Activation/ABP.md) · [OTAA](../Security_Activation/OTAA_Join.md)

<!-- refs:start -->

[b76]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=76 "Book, PDF p.76"
[b77]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=77 "Book, PDF p.77"
[b78]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=78 "Book, PDF p.78"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Getting connected · sheet 4/9  
⬅️ [Public, private & hybrid networks](Network_Types.md) · 🗺️ [LNS Overview](LNS_Overview.md) · ➡️ [Packet forwarders](Packet_Forwarders.md)
<!-- nav:end -->
