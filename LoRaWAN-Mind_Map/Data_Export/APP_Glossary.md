# APP Glossary — exporting data & IoT platforms

*Every term of Book Ch. 7 and Ch. 10, compact.*

## 1 · IoT platform — [§4.2.5 p.41–42][b41] · [§7.1 p.92–94][b92]
- **IoT platform** — the user application: imports, stores, formats and displays data; sends user commands back.
- **Three assets** — a **connector** to the AS (HTTP or MQTT; HTTPS/MQTTS in production), a **database**, a **dashboard** (web page or mobile app).
- **Uplink roles** — data import · storage (backup) · formatting (graphs, tables) · display (web interface).
- **Downlink roles** — UI display (button, text field) · user request processing · storage of the query · data transmission to the LNS.

## 2 · HTTP — [§7.2–7.3 p.94–101][b94]
- **Client / server** — the client sends **requests**, the server sends **replies** (also SMTP, FTP…).
- **HTTP GET** — request that **retrieves** data; with LoRaWAN: app = client, LNS = server (uplink).
- **API key / token** — secret that authorizes requests (header `Authorization: Bearer …`).
- **TTN Storage Integration** — TTN's HTTP GET service with temporary data storage.
- **POSTMAN** — tool to build and send HTTP requests (here: the client).
- **Polling** — requesting periodically whether data exists → many **empty** responses.
- **HTTP POST** — request that **sends** data; the reply is an acknowledgement without data.
- **LORIOT HTTP Push** — LORIOT's HTTP POST output (LNS as client) to a "Target URL for POSTs".
- **rbaskets / beeceptor** — online HTTP endpoints used as test servers.
- **LORIOT downlink command** — `POST https://eu1.loriot.io/1/rest` with `{"cmd":"tx","EUI","port","confirmed","data","appid"}`.

## 3 · MQTT — [§7.4 p.101–106][b101]
- **MQTT** — lightweight IoT protocol, **publish/subscribe** over **TCP** (port **1883**, unencrypted).
- **Broker** — central MQTT server that forwards each published message to the subscribers of its topic.
- **Publisher / subscriber** — MQTT clients that send / receive; they need **not know each other** nor **run at the same time**.
- **Topic** — hierarchy of strings separated by "/" (e.g. `House/Bedroom/Temperature`).
- **Wildcard +** — replaces **one level**; **Wildcard #** — replaces **all following levels**, last character only.
- **keepAlive** — longest silence before a client is considered disconnected.
- **cleanSession** — True: non-persistent (pending messages lost); False: persistent (pending messages kept, depending on QoS).
- **QoS 0 — at most once** — no acknowledgement; 1 frame.
- **QoS 1 — at least once** — acknowledged (PUBACK); duplicates possible; 2 frames.
- **QoS 2 — exactly once** — PUBLISH, PUBREC, PUBREL, PUBCOMP; 4 frames.
- **Mosquitto** — open-source broker (public test broker `test.mosquitto.org`). **HiveMQ** — public broker `broker.hivemq.com`. **MQTTBox** — MQTT client used as publisher/subscriber.

## 4 · MQTT with a LoRaWAN server — [§7.5 p.106–110][b106]
- **LNS as broker** — the app subscribes to `<AppID>/devices/<DevID>/up` and publishes to `<AppID>/devices/<DevID>/down` on the LNS.
- **LNS as client** — an external broker sits between LNS and app; the LNS publishes uplinks and subscribes to downlinks.
- **Actility TPX MQTT connection** — Actility's MQTT client settings (host, user, password, uplink/downlink topic patterns).
- **DevEUI_downlink** — Actility's JSON downlink message (Time, DevEUI, FPort, payload_hex).

## 5 · Platforms — [§7.6 p.110–111][b110] · [Ch. 10 p.128–131][b128]
- **Commercial IoT platform** — multi-protocol, fleet management, business apps; cloud or on-premises (Vertical M2M **CommonSense**, IoThink **KHEIRON**).
- **Low-code / no-code** — building applications by configuration (CommonSense IoT APP STUDIO).
- **Node-RED** — flow-based tool covering import, storage, dashboards and web page.
- **TICK stack** — InfluxData's **Telegraf** (import), **InfluxDB** (storage), **Chronograf** (dashboards), **Kapacitor** (processing, unused here).
- **Grafana** — dashboard tool, same purpose as Chronograf (port 3000).
- **ELK** — Elasticsearch (storage), Logstash (import), Kibana (dashboards).
- **Container name resolution** — inside Docker, containers reach each other by name (influxdb, telegraf…).

<!-- refs:start -->

[b41]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=41 "Book, PDF p.41"
[b92]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=92 "Book, PDF p.92"
[b94]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=94 "Book, PDF p.94"
[b101]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=101 "Book, PDF p.101"
[b106]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=106 "Book, PDF p.106"
[b110]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=110 "Book, PDF p.110"
[b128]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=128 "Book, PDF p.128"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › 📖 Study guide · sheet 2/11  
⬅️ [APP Overview](APP_Overview.md) · ➡️ [What an IoT platform does](IoT_Platform_Services.md)
<!-- nav:end -->
