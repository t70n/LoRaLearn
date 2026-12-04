# Public, Private & Hybrid Networks

*LNS · Book §5.1 · [p.72–76][b72] · 🎯 Core*

> **In one sentence:** With a **public operator** you only manage devices and your application; with a **private network** you own and run gateways **and** servers; a **hybrid network** — your gateways, a cloud LNS — is the middle ground the book itself uses.

## 1 · Public operator networks (Figure 84 · [p.72][b72])
- Nationwide networks: **Orange, KPN, Proximus**… usually **excellent coverage**.
- The **operator manages gateways and LoRaWAN server**; the user takes care of **devices** and **IoT platform** only.
- The user **subscribes** to a plan. Orange (2022): unlimited uplinks within the duty cycle, **€0.05 per message**, **€1/month (36 months) to €2/month** (no commitment).
- **User journey (5 steps):** buy a subscription → **register** devices on the operator platform ("Live Objects" for Orange, "Spot" for Objenious) → **activate** them → **retrieve** data on the operator platform → **redirect** data to an IoT platform.
- 2022: **165 LoRaWAN network operators in 171 countries**.

## 2 · Private networks (Figures 85–86 · [p.73–74][b73])
- **Your own gateways + your own servers**, and you administer the NS and AS.
- **LNS inside a gateway** (NS + AS, sometimes the IoT platform): one package, but **limited** capabilities — e.g. **Kerlink Wanesy SPN** (Small Private Network).
- **Buy an on-premises licence** (cost depends on features, service, number of gateways/devices): **Actility** on customer premises · **Kerlink Wanesy WMC** · **TTI The Things Stack Enterprise** · **ResIOT** NS.
- **Free and open source**: **The Things Stack** (The Things Network) · **ChirpStack**.
- **User journey (8 steps, skills needed):** buy gateways → deploy them → buy (or get free) an LNS → install it → register devices → activate → retrieve data → redirect to an IoT platform.

## Operated or private? (Table 22 · [p.74][b74])

| | **Private** | **Operated** |
|---|---|---|
| Subscription costs | none | ≈ **€1.5 / month / device** |
| Infrastructure costs | **important investment** at the beginning (gateways, servers) | included in the subscription |
| Skills required | installation, administration, maintenance | everything managed by the operator |
| Coverage | **optimized according to needs** | depends on the operator; **roaming** possible |
| Uplink | **unlimited** within the duty cycle | limited according to the subscription |
| Downlink | **unlimited** within the duty cycle | limited in number or pay-as-you-go |

## 3 · Hybrid networks (Figure 87 · [p.74–75][b74])
- **Manage the coverage** with **your own gateways**; **entrust the LNS** to a service provider → limited investment and maintenance.
- Cloud-hosted LNS: **Actility ThingPark Enterprise** · **Kerlink Wanesy Management as a Service** · **TTI TTS Enterprise (Cloud)** · **Loriot** NS (Cloud) · **ResIOT** NS (Cloud).
- Free entry tiers (limited gateways/devices): **Actility ThingPark Community** · **The Things Stack Community Edition** (TTN) · many others.
- **User journey (7 steps):** buy gateways → deploy → subscribe to a cloud LNS → declare devices → activate → retrieve data → redirect to an IoT platform.
- **The book's course uses a hybrid network**: own gateways connected to cloud LNS (Actility, TTN, Loriot…).

## Coverage (§5.1.5 · [p.76][b76])
- Public networks: coverage maps on the **operator's website**.
- Community networks: **TTN Mapper** — a device with a **GPS** sends frames; each received frame logs the device's position on a map.

## ⚠️ Traps
- In a **public** network you **don't register gateways** — you have none.
- **Hybrid ≠ private**: in hybrid you **don't run the server**.

## 🚀 Beyond the book
- **Roaming** between operators is standardized by the LoRaWAN **Backend Interfaces** (passive roaming: the visited network forwards to the home network), and **Packet Broker** interconnects many public and community networks (including TTN).
- Operators, offers and prices change fast: treat the book's 2022 figures as orders of magnitude and check current offers.

## 🔗 Links
- → [The 4 configuration steps](./Configuration_Steps.md) · related: [Network architecture](../LoRaWAN_MAC/Network_Architecture.md) · [Roaming channels](../LoRaWAN_MAC/Channels_Frequency_Plans.md)

<!-- refs:start -->

[b72]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=72 "Book, PDF p.72"
[b73]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=73 "Book, PDF p.73"
[b74]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=74 "Book, PDF p.74"
[b76]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=76 "Book, PDF p.76"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)** › Who runs the network? · sheet 3/9  
⬅️ [LNS Glossary](LNS_Glossary.md) · 🗺️ [LNS Overview](LNS_Overview.md) · ➡️ [The 4 configuration steps](Configuration_Steps.md)
<!-- nav:end -->
