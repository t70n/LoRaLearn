# MQTT with a LoRaWAN Server

*APP · Book §7.5 · [p.106–110][b106] · 🎯 Core*

> **In one sentence:** Either the **LoRaWAN server is the MQTT broker** (your app subscribes to its uplink topic and publishes on its downlink topic), or the **LoRaWAN server is an MQTT client** of an **external broker** (it publishes uplinks and subscribes to downlinks there, and so does your app, mirror-wise).

## Architecture 1 — the LoRaWAN server is the broker (Figure 125 · [p.106–107][b106])
```
 LoRaWAN server = BROKER
   uplink topic   <AppID>/devices/<DevID>/up     ◄── (1) app SUBSCRIBES
   downlink topic <AppID>/devices/<DevID>/down   ◄── (2) app PUBLISHES
```
Your MQTT client needs (from the LNS documentation): broker **URL** as exposed by the LNS · **username** · **password** · **topic to subscribe** (receive) · **topic to publish** (send).

## Architecture 2 — the LoRaWAN server is a client (Figure 126 · [p.107–108][b107])
```
 LNS (client) ──(1) publish──► topic (A) uplink ──► BROKER ──(2) subscribe── app (client)
 LNS (client) ◄─(4) subscribe── topic (B) downlink ◄─ BROKER ◄─(3) publish── app (client)
```
Both clients need: broker **URL** · **username** · **password** · topic **(A)** for receiving data · topic **(B)** for sending data.

## Worked example: Actility + HiveMQ + MQTTBox ([p.108–110][b108])
- Actility v3.6.0: *Connections › TPX › MQTT*:
  - Hostname **broker.hivemq.com:1883** · username **test** · password **test**
  - Uplink topic pattern **`mqtt/things/{DevEUI}/uplink`** · downlink **`mqtt/things/{DevEUI}/downlink`**
- Assign the connection to the device: *Device › List › your device › Connections*.
- MQTTBox: subscriber on `mqtt/things/{DevEUI}/uplink` → uplinks arrive; publisher on `…/downlink` with:
```json
{ "DevEUI_downlink": { "Time": "2021-12-12T15:38:46.882+02:00",
    "DevEUI": "Your-Device-EUI", "FPort": "1",
    "payload_hex": "9e1c4852512000220020e3831071" } }
```
→ the device receives the downlink (after its next uplink if class A).

## ⚠️ Traps
- In architecture 2 there are **three** parties (LNS, broker, app) and **everyone is a client of the broker**.
- Topic names are **server-specific**: read your LNS's documentation (the book's `<AppID>/devices/<DevID>/up` is the old TTN v2 style).
- A public broker with `test/test` credentials is for **demos only**.

## 🚀 Beyond the book
- **The Things Stack**: broker `eu1.cloud.thethings.network` (1883 / 8883 TLS), username `{app-id}@ttn`, password = an API key; topics `v3/{app-id}@ttn/devices/{device-id}/up`, downlinks on `…/down/push` (or `…/down/replace`).
- **ChirpStack v4**: `application/{application_id}/device/{dev_eui}/event/up`, downlinks on `…/command/down`.

## 🔗 Links
- ← [QoS & sessions](./MQTT_QoS_Sessions.md) · → [IoT platforms](./IoT_Platforms.md)

<!-- refs:start -->

[b106]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=106 "Book, PDF p.106"
[b107]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=107 "Book, PDF p.107"
[b108]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=108 "Book, PDF p.108"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › MQTT · sheet 8/11  
⬅️ [MQTT QoS & persistent sessions](MQTT_QoS_Sessions.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [IoT platforms](IoT_Platforms.md)
<!-- nav:end -->
