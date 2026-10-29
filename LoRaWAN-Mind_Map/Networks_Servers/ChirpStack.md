# ChirpStack

*LNS · Book §9.2–9.3 · [p.123–127][b123] · 🎯 Core*

> **In one sentence:** ChirpStack is an **open-source LNS** made of a **Gateway Bridge** (which converts any packet-forwarder protocol into **MQTT**), a **Network Server** and an **Application Server** (web UI on **8080**); with Docker it runs anywhere, and a ready-made Raspberry Pi image puts gateway and LNS in **one box**.

## Architecture (Figure 149 · [p.123][b123])
```
 Gateways ─(packet forwarder)─► Gateway Bridge ─MQTT─► Network Server ─► Application Server ─MQTT/HTTP─► IoT platform
```
- The two usual services — **NS** and **AS** — plus the **Gateway Bridge**.
- The Gateway Bridge **converts** the different packet-forwarder formats (**Semtech UDP**, **Basics Station**) into the **common MQTT** protocol used by the NS → several PFs supported **without impacting** the NS.

## Running it with Docker (§9.2.2 · [p.124][b124])
Works on a Raspberry Pi, a cloud server or a local PC, any OS or processor (follow the ChirpStack documentation). Containers on Linux (Figure 151):

| Container | Port |
|---|---|
| chirpstack-application-server | **0.0.0.0:8080 → 8080/tcp** (web interface) |
| chirpstack-network-server | — |
| chirpstack-gateway-bridge | **0.0.0.0:1700 → 1700/udp** |

- The Gateway Bridge listens on **1700/udp** because the gateway uses Semtech's **UDP** PF → that is where the gateway must send its data (Figure 152).
- The AS listens on **8080/tcp** → the configuration web UI.

## One box: ChirpStack on a Raspberry Pi gateway (§9.2.3 · [p.125][b125])
Image **chirpstack-gateway-os-full**, ready to run:
- an open-source **Linux-based embedded OS** for various LoRaWAN gateway boards (Semtech SX1301 CoreCell, IMST, RAK, RisingHF…);
- a **Gateway Bridge, Network Server and Application Server** already set up.
→ "a **one-box solution** to collect and expose IoT data quickly and easily".

## Configuring ChirpStack (§9.3 · [p.125–126][b125])
- Web UI: `http://@IP-ChirpStack:8080`, default **admin / admin**.
- The **AS can connect to one or several NS** instances; global admins add NSs during setup. Example (Figure 153): EU868 gateways and US915 gateways → Gateway Bridge (1700/udp) → **one NS per region** (8000/tcp, 8001/tcp) → one AS (8080) with a **service profile**, **applications** and **devices** → MQTT/HTTP to the application.
- Frames: *Application › myApplication › Devices › myDevice › **LORAWAN FRAMES*** (Figure 154).
- **Exporting user data** (details on the authors' website): HTTP POST client and URL for downlink; MQTT topics for uplink (subscribe) and downlink (publish) → [APP subject](../Data_Export/APP_Overview.md).

## ⚠️ Traps
- **1700/udp** = gateways → Gateway Bridge; **8080/tcp** = humans → web UI. Confusing them is the classic "gateway never shows up".
- Change the **admin/admin** default immediately.

## 🚀 Beyond the book
- **ChirpStack v4** (2022) merged NS and AS into **one `chirpstack` binary** with **multi-region** support in a single instance; the book's figures show **v3** (separate containers, `chirpstack-application-server`, `chirpstack-network-server`).
- v4 MQTT integration topics: `application/{application_id}/device/{dev_eui}/event/up` (uplinks) and `…/command/down` (downlinks).
- ChirpStack Gateway OS (v4) is based on **OpenWrt**; the Gateway Bridge can also be replaced by the on-gateway **MQTT Forwarder**.

## 🔗 Links
- ← [Hosting & IP reachability](./Hosting_Connectivity.md) · → next subject: [APP Overview](../Data_Export/APP_Overview.md) · related: [Packet forwarders](./Packet_Forwarders.md) · [MQTT](../Data_Export/MQTT_Basics.md)

<!-- refs:start -->

[b123]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=123 "Book, PDF p.123"
[b124]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=124 "Book, PDF p.124"
[b125]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=125 "Book, PDF p.125"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Running your own server · sheet 8/9  
⬅️ [Hosting & IP reachability](Hosting_Connectivity.md) · 🗺️ [LNS Overview](LNS_Overview.md) · ➡️ [LNS exercises](Self_Test/LNS_Exercises.md)
<!-- nav:end -->
