# Start Here — How to Use the LoRaWAN Mind Map

*Built from **Sylvain Montagny, "LoRa – LoRaWAN and Internet of Things for beginners"** (Université Savoie Mont Blanc, v2, July 2022, 132 pages) — [the book (PDF)][b1] · p. = **PDF page** (= printed page + 1); every "p." link opens the PDF at that page.*

> **What this is:** every notion of the book, split into **9 subjects**, each with an **Overview** (storyline, tables, traps), a **Glossary**, short **sheets** (one idea each), **exercises** with hidden answers, and a **flash-card deck** at **4 levels**. Every number of the book was **re-computed**. Boxes marked **🚀 Beyond the book** keep advanced readers up to date with the current specifications and tools.

## The 9 subjects
| # | Subject | Book | What you learn |
|---|---|---|---|
| 1 | [IoT & LPWAN](./IoT_LPWAN/IOT_Overview.md) | Ch. 1 | IoT devices, LPWAN, ISM bands, FDM/TDM/spread spectrum, CDMA codes |
| 2 | [Radio fundamentals](./Radio/RADIO_Overview.md) | Ch. 2 | dB/dBm, RSSI, sensitivity, SNR, link budget, path loss, datasheets |
| 3 | [LoRa modulation (PHY)](./LoRa_PHY/LORA_Overview.md) | Ch. 3 | chirps, SF, bit rate, coding rate, Time on Air, duty cycle, modem, energy |
| 4 | [LoRaWAN architecture & MAC](./LoRaWAN_MAC/WAN_Overview.md) | Ch. 4 | versions, architecture, classes A/B/C, confirmed frames, MAC commands, ADR, channels |
| 5 | [Security & activation](./Security_Activation/SEC_Overview.md) | Ch. 4 | NwkSKey/AppSKey, MIC, E2E security, ABP, OTAA join, replay attacks |
| 6 | [The LoRa/LoRaWAN frame](./Frame/FRAME_Overview.md) | Ch. 6 | layers, fields, payload limits, JSON, Base64, decoding a frame |
| 7 | [Networks & LoRaWAN servers (LNS)](./Networks_Servers/LNS_Overview.md) | Ch. 5, 6.2, 9 | public/private/hybrid, setup steps, packet forwarders, ChirpStack |
| 8 | [Exporting data & IoT platforms](./Data_Export/APP_Overview.md) | Ch. 7, 10 | HTTP GET/POST, MQTT (QoS, topics), IoT platforms, TICK + Grafana |
| 9 | [Designing an end-device](./End_Device/DEV_Overview.md) | Ch. 8 | stacks, 4 hardware architectures, trade-offs |

## Learning paths
**🟢 Beginner (first pass, ~6 h)**
1. Read each **Overview** in order 1 → 9 (the storyline box first).
2. Open the sheets the storyline points to; skip the **🚀 Beyond the book** boxes.
3. Do **Part A** of each exercise page (the book's own exercises).
4. Flash cards: **🟢 Beginner** level, subject by subject.

**🟡 Intermediate (consolidate)**
1. Learn the [Formula sheet](./Formula_Sheet.md) and redo every calculation without looking.
2. Read every **⚠️ Traps** section — they hold the classic mistakes.
3. Flash cards: **🟡 Intermediate** + **🟠 Advanced**; drill "cards I missed".

**🔴 Expert (stay up to date)**
1. Read all **🚀 Beyond the book** boxes and [what changed since 2022](./Updates_Since_2022.md).
2. Do **Part B** of the [SEC exercises](./Security_Activation/Self_Test/SEC_Exercises.md): verify a real MIC and decrypt real frames.
3. Flash cards: **🔴 Expert**.

## Levels used in the flash cards
| Level | Badge | Tests |
|---|---|---|
| Beginner | 🟢 | **recall** — definitions, values, names |
| Intermediate | 🟡 | **distinctions** — X vs Y, why, when |
| Advanced | 🟠 | **application** — calculations, decoding, scenarios |
| Expert | 🔴 | **synthesis & beyond the book** — design choices, spec details |

## Anatomy of a sheet
- *Italic line*: subject · book section · **page links** · 🎯 Core.
- **In one sentence** — the idea to remember.
- Body: tables and bullets, straight from the book (figures and tables re-drawn).
- 🧮 **Worked examples** — numbers re-computed.
- ⚠️ **Traps** — classic mistakes.
- 🚀 **Beyond the book** — current specifications (LoRaWAN 1.0.4/1.1, Regional Parameters RP002), tools and practice.
- 🔗 **Links** — previous/next sheet and related sheets; a navigation bar closes each sheet.

## Book ↔ sheets index
| Book section | Sheet(s) |
|---|---|
| §1.1 IoT, protocols, bands | [IoT & M2M](./IoT_LPWAN/IoT_and_M2M.md) · [LPWAN](./IoT_LPWAN/Wireless_Protocols_LPWAN.md) · [ISM bands](./IoT_LPWAN/ISM_Frequency_Bands.md) |
| §1.2–1.3 media sharing, codes | [Medium sharing](./IoT_LPWAN/Medium_Sharing.md) · [CDMA codes](./IoT_LPWAN/Spreading_Codes_CDMA.md) |
| §2.1 units, RSSI, SNR, budget | [Decibels](./Radio/Decibels_dB_dBm.md) · [RSSI/SNR](./Radio/RSSI_SNR_Sensitivity.md) · [Link budget](./Radio/Link_Budget.md) |
| §2.2–2.3 distance, datasheet | [Path loss](./Radio/Path_Loss_Range.md) · [Datasheet](./Radio/Transceiver_Datasheet.md) |
| §3.1 chirp, symbol time, ToA | [CSS](./LoRa_PHY/Chirp_Spread_Spectrum.md) · [Symbols & SF](./LoRa_PHY/Symbols_Spreading_Factor.md) · [Symbol time & bit rate](./LoRa_PHY/Symbol_Time_Bit_Rate.md) |
| §3.2 bit rates, CR, overheads, duty cycle | [Coding Rate](./LoRa_PHY/Coding_Rate.md) · [Throughput chain](./LoRa_PHY/Throughput_Chain.md) · [Duty cycle](./LoRa_PHY/Duty_Cycle_Fair_Use.md) |
| §3.3–3.5 ToA formula, Matlab, SDR, energy | [Time on Air](./LoRa_PHY/Time_on_Air.md) · [Modulation](./LoRa_PHY/Modulation_Demodulation.md) · [Energy](./LoRa_PHY/Energy_Consumption.md) |
| §4.1 Alliance, versions, regions | [Versions](./LoRaWAN_MAC/Alliance_Versions.md) · [Regional Parameters](./LoRaWAN_MAC/Regional_Parameters.md) · [LoRa vs LoRaWAN](./LoRaWAN_MAC/LoRa_vs_LoRaWAN.md) |
| §4.2 architecture, keys, E2E | [Architecture](./LoRaWAN_MAC/Network_Architecture.md) · [Session keys](./Security_Activation/Session_Keys.md) · [E2E](./Security_Activation/End_to_End_Security.md) |
| §4.3 classes | [Classes A, B, C](./LoRaWAN_MAC/Device_Classes.md) |
| §4.4–4.5 ABP, OTAA, replay | [ABP](./Security_Activation/ABP.md) · [OTAA](./Security_Activation/OTAA_Join.md) · [Replay](./Security_Activation/Replay_Frame_Counters.md) · [ABP vs OTAA](./Security_Activation/ABP_vs_OTAA.md) |
| §4.6–4.7 frame types, MAC commands | [Confirmed frames](./LoRaWAN_MAC/Confirmed_Frames.md) · [MAC commands](./LoRaWAN_MAC/MAC_Commands.md) |
| §4.8 DR, ADR, channels, power | [DR & ADR](./LoRaWAN_MAC/Data_Rates_ADR.md) · [Channels](./LoRaWAN_MAC/Channels_Frequency_Plans.md) · [Power vs range](./LoRaWAN_MAC/Power_Range_Tradeoff.md) |
| Ch. 5 networks, configuration | [Network types](./Networks_Servers/Network_Types.md) · [4 steps](./Networks_Servers/Configuration_Steps.md) |
| §6.1 layers | [Layers](./Frame/Protocol_Layers.md) · [Application](./Frame/Application_Layer.md) · [MAC fields](./Frame/MAC_Layer_Fields.md) · [PHY](./Frame/PHY_Layer.md) |
| §6.2 gateway ↔ NS | [Packet forwarders](./Networks_Servers/Packet_Forwarders.md) · [Semtech UDP](./Networks_Servers/Semtech_UDP_Protocol.md) |
| §6.3 IP frame analysis | [JSON & Base64](./Frame/JSON_Base64.md) · [Decoding](./Frame/Decoding_Walkthrough.md) |
| Ch. 7 data export | [Platform services](./Data_Export/IoT_Platform_Services.md) · [GET](./Data_Export/HTTP_GET.md) · [POST](./Data_Export/HTTP_POST.md) · [MQTT](./Data_Export/MQTT_Basics.md) · [QoS](./Data_Export/MQTT_QoS_Sessions.md) · [MQTT + LNS](./Data_Export/MQTT_LoRaWAN_Server.md) · [Platforms](./Data_Export/IoT_Platforms.md) |
| Ch. 8 end-device | [Building blocks](./End_Device/Building_Blocks_Stacks.md) · [4 architectures](./End_Device/Architecture_Comparison.md) |
| Ch. 9 own LNS | [Hosting](./Networks_Servers/Hosting_Connectivity.md) · [ChirpStack](./Networks_Servers/ChirpStack.md) |
| Ch. 10 own IoT platform | [TICK + Grafana](./Data_Export/Build_IoT_Platform.md) |

## Conventions
- **LNS** = LoRaWAN Network Server; the book's "**LoRaWAN server**" = Network Server + Application Server.
- The book (and these sheets, unless stated) follows **LoRaWAN 1.0.x** in the **EU868** region.
- Hex values are written as the book's tools display them (multi-byte fields **big-endian**), while they travel **little-endian** on air.

## 🔗 Links
→ [Formula sheet](./Formula_Sheet.md) · [Acronyms](./Acronyms.md) · [What changed since 2022](./Updates_Since_2022.md) · [🃏 Flash cards](../LoRaWAN-Flash_Cards/README.md) · [mind map](./LoRaWAN_MarkMap.md)

<!-- refs:start -->

[b1]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=1 "Book, PDF p.1"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **0 · Start here** · sheet 1/4  
🗺️ [Mind map](LoRaWAN_MarkMap.md) · ➡️ [Formula sheet & numbers to remember](Formula_Sheet.md)
<!-- nav:end -->
