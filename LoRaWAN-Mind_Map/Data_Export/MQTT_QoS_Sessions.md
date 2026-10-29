# MQTT QoS & Persistent Sessions

*APP · Book §7.4.2–7.4.4 · [p.102–104][b102] · 🎯 Core*

> **In one sentence:** MQTT offers three delivery guarantees — **QoS 0 at most once** (1 frame), **QoS 1 at least once** (2 frames, duplicates possible), **QoS 2 exactly once** (4 frames) — and messages survive a client's disconnection only with a **persistent session** (**cleanSession = 0**) **and** QoS ≥ 1 on both sides.

## QoS during one connection (§7.4.3 · Figure 119 · [p.102–103][b102])
"One connection" = from connect until the client **closes it** or stays silent beyond **keepAlive**.

| QoS | Name | Mechanism | Frames | Guarantee |
|---|---|---|---|---|
| **0** | **at most once** | "no acknowledgement": publisher → broker once, broker → subscribers once; message **deleted after sending** | **1** (PUBLISH) | none — may be lost |
| **1** | **at least once** | "with acknowledgement": each hop waits for a confirmation; message **saved until the ACK** | **2** (PUBLISH, PUBLISH Ack) | ≥ 1 delivery — **duplicates possible** if acks are late or lost |
| **2** | **exactly once** | publisher sends, waits for confirmation, then orders the release and waits again | **4** (PUBLISH, PUBLISH Received, PUBLISH Release, PUBLISH Complete) | delivered **only once**, however many retransmissions |

"Of course, a better QoS **increases the network load**: 1, 2, 4 frames" (Figure 120, [p.104][b104]).

## After a reconnection: cleanSession (§7.4.2, §7.4.4 · Table 26 · [p.102–104][b102])
- **cleanSession = True (1)** → **non-persistent** connection: undelivered messages are **lost**, whatever the QoS.
- **cleanSession = False (0)** → **persistent**: undelivered messages are **retransmitted**, depending on the QoS.

| Clean session flag | Subscriber QoS | Publisher QoS | Behaviour |
|---|---|---|---|
| True (1) | 0 / 1 / 2 | 0 / 1 / 2 | **lost** messages |
| False (0) | 0 | 0 / 1 / 2 | **lost** messages |
| False (0) | 0 / 1 / 2 | 0 | **lost** messages |
| False (0) | **1 / 2** | **1 / 2** | **all messages retransmitted** |

## ⚠️ Traps
- QoS is set **per hop** (publisher → broker, broker → subscriber): one QoS 0 hop breaks the guarantee.
- "At least once" ≠ "exactly once": QoS 1 receivers must tolerate **duplicates**.
- Persistence needs **both** cleanSession = 0 **and** QoS ≥ 1 on publisher **and** subscriber.

## 🚀 Beyond the book
- The four QoS 2 packets are named **PUBLISH, PUBREC, PUBREL, PUBCOMP**; QoS 1's ack is **PUBACK**.
- MQTT 5 replaces cleanSession with **Clean Start** + a **Session Expiry Interval**.
- For LoRaWAN uplinks, **QoS 1 + idempotent processing** (de-duplicate on DevEUI + FCnt) is the usual sweet spot.

## 🔗 Links
- ← [MQTT publish/subscribe](./MQTT_Basics.md) · → [MQTT with a LoRaWAN server](./MQTT_LoRaWAN_Server.md)

<!-- refs:start -->

[b102]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=102 "Book, PDF p.102"
[b104]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=104 "Book, PDF p.104"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › MQTT · sheet 7/11  
⬅️ [MQTT: publish / subscribe](MQTT_Basics.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [MQTT with a LoRaWAN server](MQTT_LoRaWAN_Server.md)
<!-- nav:end -->
