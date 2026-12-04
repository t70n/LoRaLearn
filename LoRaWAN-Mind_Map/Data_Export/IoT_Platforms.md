# IoT Platforms

*APP · Book §7.6 · [p.110–111][b110] · 🎯 Core*

> **In one sentence:** A commercial IoT platform is **not LoRaWAN-specific**: it federates **many protocols and networks** to manage a **fleet of assets** and build end-user applications; it connects to the LoRaWAN server via **HTTP POST or MQTT** (often through ready-made partnerships), in the **cloud** or **on-premises**.

## What they are ([p.110][b110])
- They combine **many protocols and heterogeneous networks** in one place to help companies **manage their assets** and **build end-user applications**.
- **Hundreds** exist, each with specific benefits and target markets.
- The LNS ↔ platform connection is usually **easy**, mostly **HTTP POST** and **MQTT**; some platforms have **partnerships** with LNS providers → **direct connections** (Actility's list, Figure 128).
- Delivered as a **cloud service** or **on-premises** ([p.111][b111]).

## Two examples ([p.111][b111])

| Platform | Vendor | Positioning |
|---|---|---|
| **CommonSense** | **Vertical M2M** | independent software vendor, industrial & B2B IoT, 13+ years |
| **KHEIRON IoT suite** | **IoThink** | flexible, customized IoT solutions for system integrators, device makers, machine builders, network operators |

## The three problems CommonSense addresses ([p.111][b111])
1. **Heterogeneity** of devices and technologies: LoRaWAN but also **Sigfox, NB-IoT, LTE-M, cellular 2G–5G**…
2. **Secure fleet management** of heterogeneous devices: supervision, **alerting**, **commands**, reporting.
3. **Connecting data to business applications** with a **low-code / no-code** module (**IoT APP STUDIO**) for vertical markets (smart city, smart water, smart building).

## ⚠️ Traps
- "IoT platform" ≠ "LoRaWAN server": the platform sits **after** the AS and is protocol-agnostic.
- Buying a platform trades flexibility for speed; building one (next sheet) is the opposite.

## 🔗 Links
- ← [MQTT with a LoRaWAN server](./MQTT_LoRaWAN_Server.md) · → [Build your own: TICK + Grafana](./Build_IoT_Platform.md)

<!-- refs:start -->

[b110]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=110 "Book, PDF p.110"
[b111]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=111 "Book, PDF p.111"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **8 · Exporting data & IoT platforms (Ch. 7, 10)** › Platforms · sheet 9/11  
⬅️ [MQTT with a LoRaWAN server](MQTT_LoRaWAN_Server.md) · 🗺️ [APP Overview](APP_Overview.md) · ➡️ [Build your own: TICK stack + Grafana](Build_IoT_Platform.md)
<!-- nav:end -->
