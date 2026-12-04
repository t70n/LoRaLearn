# What an IoT Platform Does

*APP · Book §4.2.5, §7.1 · [p.41–42][b41] · [p.92–94][b92] · 🎯 Core*

> **In one sentence:** Data that reaches the LoRaWAN server still has to be **imported, stored, formatted and displayed** for the user — and user commands must travel back — which is the job of the **IoT platform**, a classic web service that talks to the LoRaWAN server over **HTTP or MQTT**.

## Where it sits (Figures 34, 106 · [p.42][b42], [p.92][b92])
```
 Devices → Gateways → Network Server → Application Server ─HTTP/MQTT─► IoT platform ─► User
                                   (uplink ►, ◄ downlink)
```
- "This chapter is **independent** from the LoRa modulation and the LoRaWAN standard": the same methods apply to **any IoT protocol** ([p.92][b92]).
- With **end-to-end security**, the **IoT platform is the Application Server** itself (Figure 107, [p.93][b93]).

## Three assets ([p.41–42][b41])
1. A **connector** to the AS, usually **HTTP** or **MQTT** — non-secure versions during development, **HTTPS / MQTTS** in real deployments.
2. A **database** to store the data.
3. A **dashboard** reachable by the user (web page or mobile app).

## Its roles (Figure 108 · [p.93–94][b93])

| Uplink (device → user) | Downlink (user → device) |
|---|---|
| 1. **Data import** | 1. User interface display (button, text field…) |
| 2. Data storage (backup) | 2. User request processing |
| 3. Data formatting (graphics, tables…) | 3. Storage of the query (backup) |
| 4. Data display (web interface) | 4. **Data transmission** to the LoRaWAN server |

Ch. 7 covers the two bold roles — **import** (uplink) and **transmission** (downlink) — with **HTTP** and **MQTT**.

## ⚠️ Traps
- The IoT platform is **not part** of the LoRaWAN standard ([p.39][b39]).
- Uplink is the common case; downlink is possible but limited by the radio side ([Confirmed frames](../LoRaWAN_MAC/Confirmed_Frames.md)).

## 🔗 Links
- → [HTTP GET](./HTTP_GET.md) · [MQTT](./MQTT_Basics.md) · [IoT platforms](./IoT_Platforms.md) · related: [End-to-end security](../Security_Activation/End_to_End_Security.md)

<!-- refs:start -->

[b39]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=39 "Book, PDF p.39"
[b41]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=41 "Book, PDF p.41"
[b42]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=42 "Book, PDF p.42"
[b92]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=92 "Book, PDF p.92"
[b93]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=93 "Book, PDF p.93"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › The user side · sheet 3/11  
⬅️ [APP Glossary](APP_Glossary.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [HTTP GET: polling the LoRaWAN server](HTTP_GET.md)
<!-- nav:end -->
