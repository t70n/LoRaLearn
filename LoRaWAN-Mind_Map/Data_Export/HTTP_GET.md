# HTTP GET: Polling the LoRaWAN Server

*APP · Book §7.2 · [p.94–98][b94] · 🎯 Core*

> **In one sentence:** With **HTTP GET** the **user application is the client** that **asks** the LoRaWAN server (the HTTP server) for the data it stored — simple, but it only works for **uplink** and wastes requests **polling** for data that may not exist.

## The client–server principle (Figure 109 · [p.94–95][b94])
- Two remote entities: the **client** makes **requests**, the **server** sends **replies** (HTTP, SMTP for mail, FTP for files…).
- Key question for every integration: **"who is requesting? who is serving?"** — the LoRaWAN server or the IoT platform?

## Roles with GET (Figure 111 · [p.95–96][b95])

| Direction | HTTP client | HTTP server | Exchange |
|---|---|---|---|
| **Uplink** | **user application** (IoT platform) | **LoRaWAN server** | (1) GET request → (2) reply with the LoRaWAN data in **JSON** |
| Downlink | LoRaWAN server | user application | (3) GET request → (4) reply with the command |

To send a GET request the client needs the **URL format** of the request and an **API key** (token) authorizing it.

## Worked example: TTN Storage Integration (§7.2.3 · [p.96–97][b96])
- TTN community (v3.15.1): *Applications › your app › Integration › Storage Integration › Activate* → an HTTP GET server with **temporary data storage**; API documented under "Storage Integration API".
- Create an **API key**: *Applications › your app › API Key › Add API Key › grant all rights*.
- Client = **POSTMAN** (*Import › Raw Text*):
```bash
curl -G "https://eu1.cloud.thethings.network/api/v3/as/applications/app1/packages/storage/uplink_message" \
     -H "Authorization: Bearer $API_KEY" \
     -H "Accept: text/event-stream"
```
(replace `app1` and `$API_KEY`) → **Status 200 OK** with the uplink frames in JSON.

## Pros and cons (§7.2.4 · [p.97–98][b97])
- ✅ **Simple**: send a GET whenever you need the uplink data.
- ❌ **Uplink only**: no LoRaWAN server implements the downlink part (3)–(4).
- ❌ **Polling**: you request data **without knowing if it exists**; an irregular sensor means periodic requests with a **high chance of empty responses**. Same issue for a downlink client asking for commands that rarely exist.
- ➡️ Solution: **swap the roles** with **HTTP POST** ([HTTP POST](./HTTP_POST.md)).

## ⚠️ Traps
- With GET-uplink the **LoRaWAN server is the server** — with POST-uplink it becomes the **client**.
- TTN's Storage Integration keeps data **temporarily** — it is not your database.

## 🔗 Links
- ← [IoT platform services](./IoT_Platform_Services.md) · → [HTTP POST](./HTTP_POST.md)

<!-- refs:start -->

[b94]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=94 "Book, PDF p.94"
[b95]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=95 "Book, PDF p.95"
[b96]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=96 "Book, PDF p.96"
[b97]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=97 "Book, PDF p.97"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › HTTP · sheet 4/11  
⬅️ [What an IoT platform does](IoT_Platform_Services.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [HTTP POST: push & webhooks](HTTP_POST.md)
<!-- nav:end -->
