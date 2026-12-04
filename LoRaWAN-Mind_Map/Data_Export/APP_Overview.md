# Subject 8 — Exporting Data & IoT Platforms (Overview & Study Guide)

*Source: Book Ch. 7 "Exporting data from the LoRaWAN server" ([p.92–111][b92]) and Ch. 10 "Setting up your own user application – IoT platform" ([p.128–131][b128]) · p. = PDF page*

> **One sentence:** The **IoT platform** imports, stores, formats and displays data (and does the reverse for commands); it talks to the LoRaWAN server either with **HTTP** — **GET** (the app polls; wasteful) or **POST** (the server pushes uplinks; the app posts downlinks) — or with **MQTT** (publish/subscribe through a **broker**, with **QoS 0/1/2** and **persistent sessions**), the LNS being the broker or a client; you can buy a platform or build one, e.g. **Telegraf → InfluxDB → Grafana** in Docker.

## The storyline

```
 IoT PLATFORM (protocol-agnostic): uplink = import → store → format → display
                                   downlink = UI → process request → store → transmit
 HTTP = client/server, request/reply → WHO IS THE CLIENT?
   GET  uplink: app = client, LNS = server (TTN Storage Integration, API key) → polling, often EMPTY · no downlink
   POST uplink: LNS = client pushes (LORIOT HTTP Push) → app = server · downlink: app = client POSTs to the LNS
 MQTT = publish/subscribe via a BROKER, TCP 1883 · decoupled in space and time
   keepAlive · cleanSession · QoS 0 at most once (1 frame) · 1 at least once (2) · 2 exactly once (4)
   messages survive a disconnection only if cleanSession = 0 AND both QoS ≥ 1
   topics a/b/c · wildcards + (one level) and # (all levels below)
   LNS as BROKER (subscribe …/up, publish …/down)  or  LNS as CLIENT of an external broker (Actility + HiveMQ)
 PLATFORMS: buy (CommonSense, KHEIRON…: multi-protocol, fleet management, low-code) or build
   build: web server + dashboard + database + importer → TICK stack (Telegraf, InfluxDB, Chronograf) + Grafana, Docker
```

## Table of contents

| Section | Sheets |
|---|---|
| **The user side** | [What an IoT platform does](./IoT_Platform_Services.md) |
| **HTTP** | [HTTP GET](./HTTP_GET.md) · [HTTP POST](./HTTP_POST.md) |
| **MQTT** | [Publish/subscribe](./MQTT_Basics.md) · [QoS & persistent sessions](./MQTT_QoS_Sessions.md) · [MQTT with a LoRaWAN server](./MQTT_LoRaWAN_Server.md) |
| **Platforms** | [IoT platforms](./IoT_Platforms.md) · [Build your own: TICK + Grafana](./Build_IoT_Platform.md) |
| **Practice** | [APP exercises](./Self_Test/APP_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/APP-SelfTest-Questions.md) |

## Who is the client? (Figures 111, 113, 125, 126)

| Method | Uplink (data to the app) | Downlink (command to the device) |
|---|---|---|
| **HTTP GET** | app = **client** (requests) · LNS = **server** (replies with data) | LNS = client · app = server — *implemented by no LNS* |
| **HTTP POST** | LNS = **client** (posts data) · app = **server** (acks) | app = **client** (posts command) · LNS = **server** (acks) |
| **MQTT, LNS = broker** | app **subscribes** to the uplink topic on the LNS | app **publishes** on the downlink topic on the LNS |
| **MQTT, LNS = client** | LNS **publishes** (A) · app **subscribes** (A) on an external broker | app **publishes** (B) · LNS **subscribes** (B) |

## Take-home messages
1. Ch. 7 is **independent of LoRaWAN**: the same patterns serve any IoT protocol ([p.92][b92]).
2. With **end-to-end security**, the IoT platform **is** the Application Server ([p.92–93][b92]).
3. Always ask **"who is the client, who is the server?"** ([p.94][b94]).
4. **GET polling** wastes requests on data that may not exist; **POST** and **MQTT** push data **when it exists** ([p.97–98][b97]).
5. MQTT **decouples** publishers and subscribers: they need not know each other nor run at the same time ([p.102][b102]).
6. Higher **QoS** = more reliability **and** more frames (1/2/4) ([p.104][b104]).
7. A platform = **import + storage + dashboard + web access**; the TICK stack + Grafana in Docker is a common DIY choice ([p.129–130][b129]).

## ⚠️ Traps
- In **HTTP POST uplink**, the **LoRaWAN server is the client** — the reverse of GET.
- **QoS 1 can duplicate**; only **QoS 2** guarantees exactly once.
- `cleanSession = True` ⇒ queued messages are **lost** on reconnection, **whatever the QoS**.
- **#** must be the **last** character of a subscription; **+** matches **exactly one** level.
- Port **1883** is **unencrypted** MQTT; production uses **MQTTS/HTTPS** ([p.42][b42]).

## 🚀 For advanced users
- MQTTS (TLS) runs on **8883**; MQTT 5 replaced cleanSession by **Clean Start + Session Expiry Interval**.
- Current LNS MQTT topics: **The Things Stack** `v3/{app-id}@{tenant}/devices/{device-id}/up` (and `/down/push`); **ChirpStack v4** `application/{application_id}/device/{dev_eui}/event/up` (and `/command/down`).
- TTN calls HTTP POST integrations **webhooks**; ChirpStack offers HTTP, MQTT and many native integrations (InfluxDB, …).

## 🔗 Neighbours
← [LNS Overview](../Networks_Servers/LNS_Overview.md) · → [DEV Overview](../End_Device/DEV_Overview.md)

<!-- refs:start -->

[b42]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=42 "Book, PDF p.42"
[b92]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=92 "Book, PDF p.92"
[b94]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=94 "Book, PDF p.94"
[b97]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=97 "Book, PDF p.97"
[b102]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=102 "Book, PDF p.102"
[b104]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=104 "Book, PDF p.104"
[b128]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=128 "Book, PDF p.128"
[b129]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=129 "Book, PDF p.129"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › 📖 Study guide · sheet 1/11  
⬅️ [LNS exercises](../Networks_Servers/Self_Test/LNS_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [APP Glossary](APP_Glossary.md)
<!-- nav:end -->
