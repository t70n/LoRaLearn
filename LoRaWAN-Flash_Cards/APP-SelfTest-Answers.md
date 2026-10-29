# Subject 8 — Self-Test Answers: Exporting Data & IoT Platforms

*Questions: [APP-SelfTest-Questions.md](APP-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. The IoT Platform
📖 Review: [APP Overview](../LoRaWAN-Mind_Map/Data_Export/APP_Overview.md) · [What an IoT platform does](../LoRaWAN-Mind_Map/Data_Export/IoT_Platform_Services.md)

### APP-ST-01
**Uplink:** data **import** · **storage** (backup) · **formatting** (graphs, tables) · **display** (web interface). **Downlink:** **UI display** (buttons, text fields) · **request processing** · **storage** of the query · **transmission** to the LoRaWAN server [p.93][b93].

### APP-ST-02
The export methods (HTTP, MQTT) and the platform's roles are **the same for any IoT protocol**; nothing in them depends on LoRa or LoRaWAN [p.92][b92].

### APP-ST-03
**The Application Server itself**: it holds the AppSKey and decrypts the data (Figure 107) [p.92–93][b92].

---

## 2. HTTP GET and POST
📖 Review: [HTTP GET](../LoRaWAN-Mind_Map/Data_Export/HTTP_GET.md) · [HTTP POST](../LoRaWAN-Mind_Map/Data_Export/HTTP_POST.md)

### APP-ST-04
Two remote entities: the **client sends requests**, the **server sends replies** (HTTP, SMTP, FTP…). First question: who is the client, who is the server [p.94–95][b94].

### APP-ST-05
The **user application** (IoT platform) is the **HTTP client**; the **LoRaWAN server** is the **HTTP server** and replies with the data in **JSON** [p.95–96][b95].

### APP-ST-06
The **URL format** of the request and an **API key** (token) authorizing it [p.96][b96].

### APP-ST-07
The **Storage Integration** (TTN v3.15.1), activated per application, with temporary data storage. The client is **POSTMAN**, importing a `curl -G …/packages/storage/uplink_message` request with an `Authorization: Bearer` API key [p.96–97][b96].

### APP-ST-08
(1) **Uplink only**: no LoRaWAN server implements the GET downlink. (2) **Polling**: you request data without knowing whether it exists — an irregular sensor means many **empty responses** [p.97–98][b97].

### APP-ST-09
**Uplink**: the **LoRaWAN server** is the client (it posts the data). **Downlink**: the **user application** is the client (it posts the command) [p.98][b98].
**Trap:** this is the reverse of GET for uplinks.

### APP-ST-10
A simple **acknowledgement**, with **no data** [p.98][b98].

### APP-ST-11
**Server**: an HTTP endpoint for the application, e.g. a basket on **rbaskets.in** (or beeceptor.com) — copy its URL. **Client**: in LORIOT, *Applications › Output › Add New Output › **HTTP Push*** with that URL as "**Target URL for POSTs**" → each uplink arrives in JSON [p.99–100][b99].

### APP-ST-12
`"cmd": "tx"` · `"EUI"` (the **DevEUI**) · `"port"` (FPort) · `"confirmed"` (true/false) · `"data"` (**hex** payload) · `"appid"` (LORIOT application ID) — sent to `https://eu1.loriot.io/1/rest` with a **Bearer API token** [p.101][b101].

---

## 3. MQTT Basics
📖 Review: [MQTT publish/subscribe](../LoRaWAN-Mind_Map/Data_Export/MQTT_Basics.md)

### APP-ST-13
**Publish/subscribe**: clients **publish** messages on **topics** and **subscribe** to topics. The **broker** is the central server that **forwards each message to the subscribers as soon as it receives it** [p.101][b101].

### APP-ST-14
**TCP**, port **1883** (MQTT / TCP / IP) [p.102][b102].

### APP-ST-15
Publishers and subscribers **do not need to know each other**, and they **do not have to run at the same time** [p.102][b102].

### APP-ST-16
**keepAlive**: the longest time a client may stay silent before being considered disconnected. **cleanSession**: True = **non-persistent** session (undelivered messages lost); False = **persistent** (kept and retransmitted depending on QoS) [p.102][b102].

### APP-ST-21
A **hierarchy of strings separated by "/"** (e.g. `House/Bedroom/Temperature`). **+** replaces any string **on one level**; **#** replaces **all following levels** and must be **last** [p.104–105][b104].

### APP-ST-22
`House/+/Temperature` → **Bedroom/Temperature** and **Living Room/Temperature**. `House/#` → **all three** [p.105][b105].

### APP-ST-23
The public **Mosquitto** broker **test.mosquitto.org** and the **MQTTBox** client as both publisher and subscriber; protocol **mqtt/tcp**; publishing "test" on topic **`lorawan`** reaches the subscriber of `lorawan` [p.105–106][b105].

---

## 4. QoS and Sessions
📖 Review: [QoS & persistent sessions](../LoRaWAN-Mind_Map/Data_Export/MQTT_QoS_Sessions.md)

### APP-ST-17
- **QoS 0 "at most once"**: no acknowledgement — may be lost.
- **QoS 1 "at least once"**: acknowledged; delivered at least once.
- **QoS 2 "exactly once"**: a four-step handshake; delivered only once.

[p.103][b103]

### APP-ST-18
If a QoS 1 acknowledgement is **late or lost**, the message is **retransmitted** → a **duplicate**. QoS 2 confirms receipt, then orders the **release**, and confirms again, so retransmissions never cause a second delivery [p.103][b103].

### APP-ST-19
**1, 2 and 4** frames (PUBLISH · + PUBLISH Ack · PUBLISH, Received, Release, Complete) [p.104][b104].

### APP-ST-20
Only when **cleanSession = False** **and** the subscriber's QoS **and** the publisher's QoS are both **1 or 2**; in every other case the messages are **lost** [p.104][b104].

---

## 5. MQTT with a LoRaWAN Server
📖 Review: [MQTT with a LoRaWAN server](../LoRaWAN-Mind_Map/Data_Export/MQTT_LoRaWAN_Server.md)

### APP-ST-24
- **LNS = broker**: the app **subscribes** to the LNS's uplink topic (e.g. `<AppID>/devices/<DevID>/up`) and **publishes** to its downlink topic; you need the LNS's broker URL, username, password and topics.
- **LNS = client**: an **external broker** sits between them; the LNS **publishes** uplinks to topic A and **subscribes** to topic B; the app does the mirror.

[p.106–108][b106]

### APP-ST-25
Actility *Connections › TPX › MQTT*: host **broker.hivemq.com:1883**, username **test**, password **test**, uplink topic **`mqtt/things/{DevEUI}/uplink`**, downlink topic **`mqtt/things/{DevEUI}/downlink`**; then assign the connection to the device and use MQTTBox as subscriber and publisher [p.108–110][b108].

---

## 6. Platforms
📖 Review: [IoT platforms](../LoRaWAN-Mind_Map/Data_Export/IoT_Platforms.md) · [Build your own](../LoRaWAN-Mind_Map/Data_Export/Build_IoT_Platform.md) · [APP exercises](../LoRaWAN-Mind_Map/Data_Export/Self_Test/APP_Exercises.md)

### APP-ST-26
(1) **Heterogeneity** of devices and networks (LoRaWAN, Sigfox, NB-IoT, LTE-M, 2G–5G); (2) **secure fleet management** (supervision, alerting, commands, reporting); (3) **connecting data to business applications** with a low-code/no-code tool (IoT APP STUDIO) [p.111][b111].

### APP-ST-27
A **web page** (web server + UI), **graphics/dashboards**, **data backup** (a database), **data importation** (an HTTP endpoint or an MQTT client) [p.129][b129].

### APP-ST-28
**Telegraf** imports data (here over MQTT) · **InfluxDB** stores it · **Chronograf** formats and displays dashboards · **Kapacitor** (processing) is unused. **Grafana** is another dashboard tool with the same purpose as Chronograf [p.130][b130].

### APP-ST-29
**InfluxDB 8086/tcp** · **Grafana 3000/tcp** · **Chronograf 8888/tcp**. Containers reach each other by **container name** (`influxdb`, `telegraf`…), resolved inside Docker [p.130][b130].

### APP-ST-30
⭐ **The Things Stack**: `v3/{app-id}@{tenant}/devices/{device-id}/up`, downlinks to `…/down/push` (or `…/down/replace`). **ChirpStack v4**: `application/{application_id}/device/{dev_eui}/event/up`, downlinks to `…/command/down`.

### APP-ST-31
⭐ **Clean Start** plus a **Session Expiry Interval**; MQTT over TLS (MQTTS) usually runs on **8883**.

### APP-ST-32
⭐ QoS 1 guarantees delivery with only 2 frames, and the application simply **ignores duplicates**: an uplink is uniquely identified by **DevEUI + FCnt** (the frame counter only increases).

---

## 7. Multiple Choice
📖 Review: [APP Overview](../LoRaWAN-Mind_Map/Data_Export/APP_Overview.md)

### APP-MC-01
**Key:** A F · B T · C T · D F
- **A — False.** With GET the **application asks**; the server answers [p.95][b95].
- **B — True.** [p.98][b98].
- **C — True.** [p.98][b98].
- **D — False.** **No** LoRaWAN server implements it [p.97][b97].

### APP-MC-02
**Key:** A F · B T · C T · D F
- **A — False.** They need not run at the same time [p.102][b102].
- **B, C — True.** [p.105][b105].
- **D — False.** MQTT runs over **TCP** [p.102][b102].

### APP-MC-03
**Key:** A T · B F · C F · D T
- **A — True.** [p.104][b104].
- **B — False.** True = **non-persistent**: messages are lost [p.102][b102].
- **C — False.** QoS 1 = **at least** once (duplicates possible) [p.103][b103].
- **D — True.** Table 26 [p.104][b104].

<!-- refs:start -->

[b92]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=92 "Book, PDF p.92"
[b93]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=93 "Book, PDF p.93"
[b94]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=94 "Book, PDF p.94"
[b95]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=95 "Book, PDF p.95"
[b96]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=96 "Book, PDF p.96"
[b97]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=97 "Book, PDF p.97"
[b98]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=98 "Book, PDF p.98"
[b99]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=99 "Book, PDF p.99"
[b101]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=101 "Book, PDF p.101"
[b102]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=102 "Book, PDF p.102"
[b103]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=103 "Book, PDF p.103"
[b104]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=104 "Book, PDF p.104"
[b105]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=105 "Book, PDF p.105"
[b106]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=106 "Book, PDF p.106"
[b108]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=108 "Book, PDF p.108"
[b111]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=111 "Book, PDF p.111"
[b129]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=129 "Book, PDF p.129"
[b130]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=130 "Book, PDF p.130"

<!-- refs:end -->
