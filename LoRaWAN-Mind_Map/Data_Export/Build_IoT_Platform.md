# Build Your Own IoT Platform: TICK Stack + Grafana

*APP · Book Ch. 10 · [p.128–131][b128] · 🎯 Core*

> **In one sentence:** A home-made IoT platform needs four functions — **import** (HTTP endpoint or MQTT client), **storage** (a database), **dashboards** and a **web page** — and a classic recipe is InfluxData's **TICK stack** (**Telegraf → InfluxDB → Chronograf**) plus **Grafana**, all in **Docker** containers.

## What to build (Table 30 · [p.129][b129])

| What do we want? | How? | Possible technologies |
|---|---|---|
| A **web page** for the user | a web server + a user interface | **Nginx**, **Apache** · Grafana, Chronograf, Kibana · Node-RED |
| **Graphics, tables, gauges** | a monitoring solution / dashboard libraries | **Grafana**, **Chronograf**, **Kibana** · Plotly **Dash**, **Highcharts** · Node-RED |
| **Data backup** | a **database** | **InfluxDB**, **Elasticsearch** · SQLite, MySQL, Prometheus · Node-RED |
| **Data importation** | an **HTTP endpoint**, an **MQTT subscriber or publisher** | **Telegraf**, **Logstash** · Python, Mosquitto (HTTP/MQTT) · Node-RED |

Three families appear: **Node-RED** (all-in-one), **TICK + Grafana**, **ELK** (Elasticsearch, Logstash, Kibana), or hand-made blocks.

## The TICK stack (§10.2 · [p.130][b130])

| Component | Role |
|---|---|
| **Telegraf** | **data import** (here from the LoRaWAN server via **MQTT**) |
| **InfluxDB** | **storage** (time-series database) |
| **Chronograf** | **formatting & dashboard** display |
| **Kapacitor** | processing/alerting — **not used** in the demo |
| + **Grafana** | dashboards, **same purpose as Chronograf** |

## Docker deployment (Figures 155–156 · [p.130][b130])

| Container | Port |
|---|---|
| Telegraf | — (pushes to InfluxDB on tcp 8086) |
| InfluxDB | **8086/tcp** |
| Grafana | **3000/tcp** (web access) |
| Chronograf | **8888/tcp** (web access) |

- Inside Docker, containers reach each other by **container name** (`influxdb`, `telegraf`…), resolved to their internal IP.
- Whole setup on GitHub: **SylvainMontagny/dashboard-lorawan** (+ video on the authors' website) ([p.131][b131]).

## ⚠️ Traps
- Telegraf is the **importer** (not a database); InfluxDB stores; Grafana/Chronograf only **display**.

## 🚀 Beyond the book
- InfluxDB 2.x/3.x changed the APIs (tokens, buckets, Flux/SQL) — pin versions in your `docker-compose.yml`.
- Many LNS integrate directly with InfluxDB (e.g. ChirpStack's InfluxDB integration), skipping Telegraf.

## 🔗 Links
- ← [IoT platforms](./IoT_Platforms.md) · → next subject: [DEV Overview](../End_Device/DEV_Overview.md) · related: [Docker](../Networks_Servers/Hosting_Connectivity.md)

<!-- refs:start -->

[b128]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=128 "Book, PDF p.128"
[b129]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=129 "Book, PDF p.129"
[b130]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=130 "Book, PDF p.130"
[b131]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=131 "Book, PDF p.131"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › Platforms · sheet 10/11  
⬅️ [IoT platforms](IoT_Platforms.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [APP exercises](Self_Test/APP_Exercises.md)
<!-- nav:end -->
