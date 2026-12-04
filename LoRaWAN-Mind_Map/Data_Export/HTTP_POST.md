# HTTP POST: Push & Webhooks

*APP · Book §7.3 · [p.98–101][b98] · 🎯 Core*

> **In one sentence:** HTTP POST **swaps the roles**: for uplinks the **LoRaWAN server becomes the client** and **posts** each message to the application's HTTP server as soon as it arrives; for downlinks the **application is the client** and posts commands to the server's REST API.

## Roles with POST (Figure 113 · [p.98][b98])

| Direction | HTTP client | HTTP server | Exchange |
|---|---|---|---|
| **Uplink** | **LoRaWAN server** | **user application** | (1) POST with the data → (2) simple **acknowledgement**, no data |
| **Downlink** | **user application** | **LoRaWAN server** | (3) POST with the command → (4) acknowledgement |

"The user application will not ask the LoRaWAN server for the information; rather the LoRaWAN server will **provide it by itself**."

## Uplink example: LORIOT "HTTP Push Output" (§7.3.1 · [p.99–100][b99])
1. **Server side (the app):** use an online HTTP endpoint — **rbaskets.in** or **beeceptor.com**. Create a *basket*, keep its token, open it, copy its URL.
2. **Client side (LORIOT v7.0.14):** *Applications › your app › Output › Add New Output › HTTP Push* → paste the URL in "**Target URL for POSTs**".
3. Send data from the device → it arrives in **JSON** in the basket.
(The procedure is similar for Actility, TTN, ChirpStack, LoRa Cloud…)

## Downlink example: LORIOT REST API ([p.100–101][b100])
- The **server already exists in every LNS** (LORIOT, Actility, TTN…); the client is **POSTMAN**.
```bash
curl --location --request POST 'https://eu1.loriot.io/1/rest' \
  --header 'Content-Type: application/json' \
  --header 'Authorization: Bearer <API TOKEN>' \
  --data-raw '{ "cmd": "tx", "EUI": "XXXXXXXXXXXXXXXX", "port": XX,
                "confirmed": false, "data": "ABCDEF", "appid": "XXXXXXXX" }'
```

| Field | Meaning |
|---|---|
| `<API TOKEN>` | *Application › Access Token › Generate authentication token* |
| `"EUI"` | the device's **DevEUI** |
| `"appid"` | LORIOT application ID (4 bytes) |
| `"confirmed"` | true / false (confirmed downlink or not) |
| `"data"` | **hexadecimal** data to send |
| `"port"` | FPort |

## ⚠️ Traps
- POST-uplink: the **app must be reachable** from the Internet (it is a server) — a laptop behind NAT won't receive anything.
- The downlink is only **queued** by the server: a class A device gets it after its next uplink.

## 🚀 Beyond the book
- TTN/TTS calls these POST integrations **webhooks** (uplink, join, ack… events → your URL; downlinks via its API); ChirpStack has an **HTTP integration**.
- Protect your endpoint: **HTTPS**, a secret header or token, and reply quickly (200 OK) to avoid retries.

## 🔗 Links
- ← [HTTP GET](./HTTP_GET.md) · → [MQTT publish/subscribe](./MQTT_Basics.md)

<!-- refs:start -->

[b98]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=98 "Book, PDF p.98"
[b99]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=99 "Book, PDF p.99"
[b100]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=100 "Book, PDF p.100"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › HTTP · sheet 5/11  
⬅️ [HTTP GET: polling the LoRaWAN server](HTTP_GET.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [MQTT: publish / subscribe](MQTT_Basics.md)
<!-- nav:end -->
