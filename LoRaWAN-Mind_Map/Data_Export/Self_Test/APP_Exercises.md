# APP — Exercises (answers hidden: click ▸ to reveal)

*Scenario exercises on data export and IoT platforms*

---

**E1 — Who is the client?** For each case name the HTTP client and server: (a) your Python script fetches the uplinks stored by the LoRaWAN server; (b) the LoRaWAN server pushes each uplink to your web service; (c) your dashboard sends a command to the LoRaWAN server.
<details><summary>Answer</summary>

(a) **GET**: script = client, LoRaWAN server = server · (b) **POST uplink**: LoRaWAN server = client, your service = server · (c) **POST downlink**: dashboard = client, LoRaWAN server = server. → [HTTP GET](../HTTP_GET.md) · [HTTP POST](../HTTP_POST.md)
</details>

**E2 — Polling cost.** A sensor sends 1 uplink every 6 hours at random times. Your app polls with HTTP GET every minute. How many requests per day, how many useful? What do you switch to?
<details><summary>Answer</summary>

1,440 requests/day for **4** useful → ≈ **99.7 % empty**. Switch to **HTTP POST** (the server pushes) or **MQTT** (subscribe). → [HTTP GET](../HTTP_GET.md)
</details>

**E3 — Wildcards.** Topics: `House/Bedroom/Temperature`, `House/Bedroom/Noise`, `House/Living Room/Temperature`, `House/Garden/Soil/Humidity`. Which match `House/+/Temperature`? `House/#`? `House/+`? `+/+/Noise`?
<details><summary>Answer</summary>

`House/+/Temperature` → **Bedroom/Temperature, Living Room/Temperature** · `House/#` → **all four** · `House/+` → **none** (all topics have ≥ 3 levels) · `+/+/Noise` → **House/Bedroom/Noise**. → [MQTT](../MQTT_Basics.md)
</details>

**E4 — QoS frames.** 100 messages go from a publisher to the broker. How many MQTT frames on that hop at QoS 0, 1 and 2? Which QoS risks duplicates?
<details><summary>Answer</summary>

**100**, **200**, **400** frames. **QoS 1** may duplicate (retransmission after a lost/late PUBACK); QoS 2 delivers exactly once. → [QoS](../MQTT_QoS_Sessions.md)
</details>

**E5 — Persistence.** A subscriber (QoS 1, cleanSession = False) disconnects for 10 minutes while a publisher sends 5 messages at QoS 0. How many does it get on reconnection? And if the publisher used QoS 1?
<details><summary>Answer</summary>

Publisher QoS 0 → **0** (lost: the publisher asked for no guarantee). Publisher QoS 1 (and subscriber QoS 1, cleanSession False) → **all 5** retransmitted. → [QoS](../MQTT_QoS_Sessions.md)
</details>

**E6 — Broker or client?** Your LNS exposes topics `app1/devices/sensor7/up` and `…/down`. Which architecture is it, what do you configure in your MQTT client, and what does your app do for each direction?
<details><summary>Answer</summary>

**LNS = broker.** Configure the broker URL, username, password, the uplink topic and the downlink topic. Uplink: **subscribe** to `…/up`; downlink: **publish** to `…/down`. → [MQTT + LNS](../MQTT_LoRaWAN_Server.md)
</details>

**E7 — Design a platform.** Pick one tool per function to receive LoRaWAN uplinks over MQTT, store them, draw graphs and serve a web page, and say what each one does.
<details><summary>Answer</summary>

**Telegraf** (MQTT import) → **InfluxDB** (time-series storage) → **Grafana** (dashboards and web access). Alternatives: Node-RED alone; ELK; Python + SQLite + Plotly Dash. → [Build your own](../Build_IoT_Platform.md)
</details>

**E8 — End-to-end.** Your security policy forbids the network operator from reading payloads. Which component must hold the AppSKey, and how does that change the IoT platform's role?
<details><summary>Answer</summary>

Your **own Application Server** (or Join Server) must hold the **AppSKey**; the operator's NS forwards **encrypted** payloads. The IoT platform then **is** the AS: it decrypts. → [End-to-end security](../../Security_Activation/End_to_End_Security.md)
</details>

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › Practice · sheet 11/11  
⬅️ [Build your own: TICK stack + Grafana](../Build_IoT_Platform.md) · 🗺️ [APP Overview](../APP_Overview.md) · ➡️ [DEV Overview](../../End_Device/DEV_Overview.md)
<!-- nav:end -->
