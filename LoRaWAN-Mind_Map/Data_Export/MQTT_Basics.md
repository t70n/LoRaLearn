# MQTT: Publish / Subscribe

*APP · Book §7.4.1–7.4.2, §7.4.5–7.4.7 · [p.101–106][b101] · 🎯 Core*

> **In one sentence:** MQTT is a **lightweight publish/subscribe** protocol over **TCP**: clients **publish** messages on **topics** to a central **broker**, which immediately forwards them to every client **subscribed** to those topics — no polling, and publishers and subscribers never need to know each other.

## The model (Figure 116 · [p.101][b101])
```
 Publisher 1 ──"Temperature"──►            ┌─► Subscriber (subscribed to the topic)
                                 BROKER ───┤
 Publisher 2 ──"Humidity"────►            └─► …
```
- Not request/reply: data is **transmitted to the subscriber as soon as the broker receives it** → no requesting data whose arrival time is unknown.
- To receive a topic's data, a subscriber must **first subscribe** to that topic.
- **Publishers and subscribers do not need to know each other** and **do not have to run at the same time** ([p.102][b102]).

## The stack (Figure 117 · [p.102][b102])
MQTT (application) / **TCP** (transport) / IP (network) — visible in Wireshark; **TCP port 1883** for unencrypted MQTT.

## Connecting to the broker (§7.4.2 · [p.102][b102])
- **keepAlive** — the longest period a client may stay silent before being considered **disconnected**.
- **cleanSession** — what happens to undelivered messages after a disconnection → [QoS & sessions](./MQTT_QoS_Sessions.md).

## Topics and wildcards (§7.4.5 · [p.104–105][b104])
A topic is a **hierarchy of strings separated by "/"** (Figure 121):

| Topic | Detail |
|---|---|
| `House/Bedroom/Temperature` | temperature of the bedroom |
| `House/Bedroom/Noise` | noise of the bedroom |
| `House/Living Room/Temperature` | temperature of the living room |

| Wildcard | Rule | Example |
|---|---|---|
| **+** | replaces any string **on one level** | `House/+/Temperature` → temperature of **all rooms** |
| **#** | replaces **all subsequent levels**; must be at the **end** | `House/#` → **all measurements** of all rooms |

## A first test (§7.4.6–7.4.7 · [p.105–106][b105])
- Broker: **Mosquitto** (public test broker **test.mosquitto.org**); clients: **MQTTBox** as publisher and subscriber.
- MQTTBox client settings: protocol **mqtt / tcp**, host **test.mosquitto.org**.
- Publish `"test"` on topic **`lorawan`** → the subscriber of `lorawan` receives `"test"` (Figure 124).

## ⚠️ Traps
- **Everyone is a client** except the broker: a "publisher" and a "subscriber" are both MQTT **clients**.
- `+` matches **exactly one** level (`House/+` does **not** match `House/Bedroom/Noise`); `#` matches **zero or more** levels.
- Public test brokers are **readable by anyone**: never publish real data there.

## 🚀 Beyond the book
- MQTT over TLS: **8883**; MQTT over WebSockets for browsers.
- **Retained messages** (the broker keeps the last value of a topic for new subscribers) and **Last Will** messages are handy for device-status dashboards.

## 🔗 Links
- ← [HTTP POST](./HTTP_POST.md) · → [QoS & persistent sessions](./MQTT_QoS_Sessions.md)

<!-- refs:start -->

[b101]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=101 "Book, PDF p.101"
[b102]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=102 "Book, PDF p.102"
[b104]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=104 "Book, PDF p.104"
[b105]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=105 "Book, PDF p.105"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › MQTT · sheet 6/11  
⬅️ [HTTP POST: push & webhooks](HTTP_POST.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [MQTT QoS & persistent sessions](MQTT_QoS_Sessions.md)
<!-- nav:end -->
