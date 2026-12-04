---
title: LoRaWAN
markmap:
  colorFreezeLevel: 2
  initialExpandLevel: 2
---

# LoRaWAN

## 0 · Start here

- [🧭 How to use this map — learning paths, levels, book ↔ sheet index](./Start_Here.md)
- [🧮 Formula sheet & numbers to remember](./Formula_Sheet.md) - dB · link budget · path loss · Tsymbol · bit rate · Time on Air · duty cycle
- [📘 Acronyms A–Z](./Acronyms.md) - the book's list, completed
- [🆕 What changed since 2022](./Updates_Since_2022.md) - specifications, servers, devices and data tools after the book's edition
- [🃏 Flash cards — 9 subjects × 4 levels](../LoRaWAN-Flash_Cards/README.md)

---

## 1 · IoT & LPWAN (Ch. 1)

### 📖 Study guide

- [📖 IOT Overview — storyline, take-home messages, traps](./IoT_LPWAN/IOT_Overview.md)
- [📘 IOT Glossary](./IoT_LPWAN/IOT_Glossary.md)

### The IoT device

- [IoT, M2M & the IoT end-device](./IoT_LPWAN/IoT_and_M2M.md) - machines talk without humans · low power, low compute, small, cheap · + wireless link

### Choosing a wireless technology

- [Range × bandwidth × power: where LPWAN sits](./IoT_LPWAN/Wireless_Protocols_LPWAN.md) - NFC … 5G · the missing axis is power · LPWAN = NB-IoT, LTE-M, Sigfox, LoRaWAN
- [Free (ISM) frequency bands](./IoT_LPWAN/ISM_Frequency_Bands.md) - no licence, no fee · 13.56 MHz · 433 · 868 · 2.4 GHz · 5 GHz · LoRaWAN in Europe = 868 MHz only

### Sharing the medium

- [FDM · TDM · Spread spectrum](./IoT_LPWAN/Medium_Sharing.md) - LoRa uses all three · devices are not synchronized → collisions
- [Spreading codes (CDMA): worked example](./IoT_LPWAN/Spreading_Codes_CDMA.md) - Hadamard matrix · 3 users, 1 channel, same time · orthogonality · SF = LoRa's "codes"

### Practice

- [IOT exercises (answers hidden)](./IoT_LPWAN/Self_Test/IOT_Exercises.md)
- [🃏 IOT flash cards](../LoRaWAN-Flash_Cards/IOT-SelfTest-Questions.md)

---

## 2 · Radio fundamentals (Ch. 2)

### 📖 Study guide

- [📖 RADIO Overview — storyline, formula sheet, traps](./Radio/RADIO_Overview.md)
- [📘 RADIO Glossary](./Radio/RADIO_Glossary.md)

### Units

- [Decibels: dB & dBm](./Radio/Decibels_dB_dBm.md) - 10·log10 of a ratio · +3 dB ≈ ×2 · +10 dB = ×10 · 0 dBm = 1 mW · 2 W = 33 dBm

### Receiving a signal

- [RSSI, sensitivity & SNR](./Radio/RSSI_SNR_Sensitivity.md) - received only if RSSI > sensitivity AND SNR > threshold
- [Link budget](./Radio/Link_Budget.md) - PT − sensitivity · 13 + 2 − 60 + 2 = −43 dBm · LoRa ≈ 157 dB vs LTE ≈ 130 dB
- [Path loss & theoretical range](./Radio/Path_Loss_Range.md) - Loss = 10·log10(D²·F²·1755) · 157 dB → 1,946 km on paper · record 832 km with 25 mW

### Reading a datasheet

- [SX1262 features & the SF–SNR table](./Radio/Transceiver_Datasheet.md) - 170 dB = 22 dBm + 148 dB · EU 14 dBm → 162 dB · SF12 decodes 20 dB below the noise

### Practice

- [RADIO exercises](./Radio/Self_Test/RADIO_Exercises.md)
- [🃏 RADIO flash cards](../LoRaWAN-Flash_Cards/RADIO-SelfTest-Questions.md)

---

## 3 · LoRa modulation — PHY (Ch. 3)

### 📖 Study guide

- [📖 LORA Overview — storyline, formula sheet, the chapter's numbers](./LoRa_PHY/LORA_Overview.md)
- [📘 LORA Glossary](./LoRa_PHY/LORA_Glossary.md)

### The chirp

- [Chirp Spread Spectrum (CSS)](./LoRa_PHY/Chirp_Spread_Spectrum.md) - radar pulse · sweeps Fch − BW/2 → Fch + BW/2 · 868.1 MHz/125 kHz → 868.0375–868.1625 MHz
- [Symbols & Spreading Factor](./LoRa_PHY/Symbols_Spreading_Factor.md) - 1 symbol = SF bits · 2^SF possible symbols (= chips) · the value is the start frequency

### Speed

- [Symbol time & bit rate](./LoRa_PHY/Symbol_Time_Bit_Rate.md) - Tsym = 2^SF / BW · Rb = SF·BW / 2^SF · SF7: 6,836 bps · SF12: 366 bps
- [Coding Rate (error correction)](./LoRa_PHY/Coding_Rate.md) - 4/5 … 4/8 · overhead 1.25 … 2 · SF7 5,469 bps · SF12 293 bps
- [Time on Air](./LoRa_PHY/Time_on_Air.md) - preamble 8 + 4.25 symbols · n_symbol formula · 14 bytes: 46.3 ms (SF7), 1,155 ms (SF12)
- [The throughput chain: 6,836 bps → 1.73 bps](./LoRa_PHY/Throughput_Chain.md) - coding rate → PHY overhead → 13-byte LoRaWAN header → 1 % duty cycle

### Rules of the air

- [Duty cycle & fair-use policies](./LoRa_PHY/Duty_Cycle_Fair_Use.md) - EU868: 1 % per sub-band · stay silent 99 × ToA · TTN: 30 s airtime/day, 10 downlinks/day

### Inside the modem

- [Modulation & demodulation](./LoRa_PHY/Modulation_Demodulation.md) - chirp × local oscillator · de-chirp with a down-chirp · FFT → symbol index n · a real frame on an SDR
- [Energy consumption](./LoRa_PHY/Energy_Consumption.md) - 7 factors · Time on Air × TX power dominate · years on a battery

### Practice

- [LORA exercises](./LoRa_PHY/Self_Test/LORA_Exercises.md)
- [🃏 LORA flash cards](../LoRaWAN-Flash_Cards/LORA-SelfTest-Questions.md)

---

## 4 · LoRaWAN architecture & MAC (Ch. 4)

### 📖 Study guide

- [📖 WAN Overview — storyline, tables, traps](./LoRaWAN_MAC/WAN_Overview.md)
- [📘 WAN Glossary](./LoRaWAN_MAC/WAN_Glossary.md)

### The standard and its documents

- [LoRa Alliance & protocol versions](./LoRaWAN_MAC/Alliance_Versions.md) - non-profit, 2015 · 1.0.0 → 1.0.4 and 1.1 · this book = 1.0.x
- [Regional Parameters](./LoRaWAN_MAC/Regional_Parameters.md) - companion document since 1.0.2 · frequencies, data rates, power, payload size per region
- [LoRa vs LoRaWAN](./LoRaWAN_MAC/LoRa_vs_LoRaWAN.md) - modulation + PHY frame vs network architecture + secure MAC layer

### Network architecture

- [End-devices, gateways, Network Server, Application Server, IoT platform](./LoRaWAN_MAC/Network_Architecture.md) - gateways forward everything · NS deduplicates & authenticates · AS decrypts

### Device classes & downlink

- [Classes A, B, C](./LoRaWAN_MAC/Device_Classes.md) - A: RX1 at 1 s, RX2 at 2 s · B: beacon-scheduled slots · C: always listening · downlink via the last uplink's gateway
- [Confirmed & unconfirmed frames](./LoRaWAN_MAC/Confirmed_Frames.md) - MType · ACK flag · FPending · keep downlinks rare

### Network management

- [MAC commands](./LoRaWAN_MAC/MAC_Commands.md) - CID 0x02 – 0x0D · LinkCheck, LinkADR, DevStatus … · never reach the application
- [Data Rate & Adaptive Data Rate (ADR)](./LoRaWAN_MAC/Data_Rates_ADR.md) - DR0 = SF12 … DR5 = SF7 · DR6 = SF7/250 kHz · the NS decides · LinkADRReq piggybacked · ADRAckReq · NbTrans
- [Channels & frequency plans (EU868)](./LoRaWAN_MAC/Channels_Frequency_Plans.md) - 868.1/.3/.5 mandatory · 867.1 – 867.9 via CFList · RX2 869.525 MHz · roaming plan
- [Power, SF & range trade-off](./LoRaWAN_MAC/Power_Range_Tradeoff.md) - SF − 1 halves ToA but costs 2.5 dB · SF7 −123 dBm … SF12 −137 dBm

### Practice

- [WAN exercises](./LoRaWAN_MAC/Self_Test/WAN_Exercises.md)
- [🃏 WAN flash cards](../LoRaWAN-Flash_Cards/WAN-SelfTest-Questions.md)

---

## 5 · Security & activation (Ch. 4)

### 📖 Study guide

- [📖 SEC Overview — storyline, key table, traps](./Security_Activation/SEC_Overview.md)
- [📘 SEC Glossary](./Security_Activation/SEC_Glossary.md)

### Two session keys

- [NwkSKey & AppSKey: authenticate, encrypt](./Security_Activation/Session_Keys.md) - AES-128 · 4-byte MIC · encrypt then MIC · decrypt only after authentication
- [End-to-end security](./Security_Activation/End_to_End_Security.md) - NS + AS in one place = no E2E · clear payload in the server = red flag · Join Server

### Activation

- [ABP — Activation By Personalization](./Security_Activation/ABP.md) - DevAddr, NwkSKey, AppSKey stored on both sides · works at once
- [OTAA — the Join procedure](./Security_Activation/OTAA_Join.md) - DevEUI, JoinEUI, AppKey → Join-Request / Join-Accept → DevAddr + session keys

### Attacks & counters

- [Replay attacks & frame counters](./Security_Activation/Replay_Frame_Counters.md) - FCnt must increase · the reset problem and 3 fixes · DevNonce protects the join
- [ABP vs OTAA](./Security_Activation/ABP_vs_OTAA.md) - stored keys · changing network · DLSettings, RXDelay, CFList only via OTAA · Table 14

### Practice

- [SEC exercises (incl. decrypting a real frame)](./Security_Activation/Self_Test/SEC_Exercises.md)
- [🃏 SEC flash cards](../LoRaWAN-Flash_Cards/SEC-SelfTest-Questions.md)

---

## 6 · The LoRa / LoRaWAN frame (Ch. 6)

### 📖 Study guide

- [📖 FRAME Overview — byte map, storyline, traps](./Frame/FRAME_Overview.md)
- [📘 FRAME Glossary](./Frame/FRAME_Glossary.md)

### Three layers

- [Protocol layers & encapsulation](./Frame/Protocol_Layers.md) - Application / LoRa MAC / LoRa PHY · who adds what
- [Application layer & FUOTA ports](./Frame/Application_Layer.md) - free format, AppSKey-encrypted · ports 200 multicast · 201 fragmentation · 202 clock sync · 203 firmware
- [MAC layer fields](./Frame/MAC_Layer_Fields.md) - MHDR 1 · DevAddr 4 · FCtrl 1 · FCnt 2 · FOpts 0–15 · FPort 1 · FRMPayload N · MIC 4 · max 51 / 115 / 242 bytes
- [PHY layer](./Frame/PHY_Layer.md) - preamble 12.25 symbols · explicit header 20 bits at CR 4/8 · 2-byte CRC

### On the IP side

- [JSON & Base64](./Frame/JSON_Base64.md) - name/value pairs · 6 bits per character · 0x4869 → "SGk=" · "AA" → "QUE="
- [Decoding an uplink, field by field](./Frame/Decoding_Walkthrough.md) - QNMaASYABwAP1obuUHQ= → 40 · 26011AD3 · 00 · 0007 · 0F · D6 · 86EE5074 → payload 01

### Practice

- [FRAME exercises](./Frame/Self_Test/FRAME_Exercises.md)
- [🃏 FRAME flash cards](../LoRaWAN-Flash_Cards/FRAME-SelfTest-Questions.md)

---

## 7 · Networks, gateways & LoRaWAN servers — LNS (Ch. 5, 6.2, 9)

### 📖 Study guide

- [📖 LNS Overview — storyline, decision table, traps](./Networks_Servers/LNS_Overview.md)
- [📘 LNS Glossary](./Networks_Servers/LNS_Glossary.md)

### Who runs the network?

- [Public, private & hybrid networks](./Networks_Servers/Network_Types.md) - operator vs own servers vs own gateways + cloud LNS · Table 22 · coverage maps

### Getting connected

- [The 4 configuration steps](./Networks_Servers/Configuration_Steps.md) - gateway configuration → gateway registration → device registration → device configuration
- [Packet forwarders](./Networks_Servers/Packet_Forwarders.md) - Semtech UDP (deprecated) · LoRa Basics Station (TLS, updates) · Actility LRR
- [Semtech UDP protocol: PUSH_DATA / PUSH_ACK](./Networks_Servers/Semtech_UDP_Protocol.md) - UDP 1700 · version 0x02 · token · gateway EUI · rxpk JSON

### Running your own server

- [Hosting & IP reachability](./Networks_Servers/Hosting_Connectivity.md) - 4 IP scenarios · outbound NAT works · Docker & Docker Compose
- [ChirpStack](./Networks_Servers/ChirpStack.md) - Gateway Bridge → MQTT · Network Server · Application Server (8080) · UDP 1700 · multi-region · Gateway OS

### Practice

- [LNS exercises](./Networks_Servers/Self_Test/LNS_Exercises.md)
- [🃏 LNS flash cards](../LoRaWAN-Flash_Cards/LNS-SelfTest-Questions.md)

---

## 8 · Exporting data & IoT platforms (Ch. 7, 10)

### 📖 Study guide

- [📖 APP Overview — storyline, who-is-client table, traps](./Data_Export/APP_Overview.md)
- [📘 APP Glossary](./Data_Export/APP_Glossary.md)

### The user side

- [What an IoT platform does](./Data_Export/IoT_Platform_Services.md) - uplink: import, store, format, display · downlink: UI, process, store, transmit

### HTTP

- [HTTP GET: polling the LoRaWAN server](./Data_Export/HTTP_GET.md) - client asks, server answers · app = client · TTN Storage Integration · empty polls
- [HTTP POST: push & webhooks](./Data_Export/HTTP_POST.md) - roles swapped · LNS posts uplinks · app posts downlinks · LORIOT HTTP Push

### MQTT

- [MQTT: publish / subscribe](./Data_Export/MQTT_Basics.md) - broker · topics · TCP 1883 · keepAlive · wildcards + and #
- [MQTT QoS & persistent sessions](./Data_Export/MQTT_QoS_Sessions.md) - QoS 0 / 1 / 2 = 1 / 2 / 4 frames · cleanSession · Table 26
- [MQTT with a LoRaWAN server](./Data_Export/MQTT_LoRaWAN_Server.md) - LNS as broker vs LNS as client · Actility + HiveMQ

### Platforms

- [IoT platforms](./Data_Export/IoT_Platforms.md) - multi-protocol · fleet management · CommonSense, KHEIRON · cloud or on-premises
- [Build your own: TICK stack + Grafana](./Data_Export/Build_IoT_Platform.md) - Telegraf → InfluxDB → Chronograf / Grafana · Docker · Table 30

### Practice

- [APP exercises](./Data_Export/Self_Test/APP_Exercises.md)
- [🃏 APP flash cards](../LoRaWAN-Flash_Cards/APP-SelfTest-Questions.md)

---

## 9 · Designing an end-device (Ch. 8)

### 📖 Study guide

- [📖 DEV Overview — storyline, comparison, traps](./End_Device/DEV_Overview.md)
- [📘 DEV Glossary](./End_Device/DEV_Glossary.md)

### What a device needs

- [Building blocks & LoRaWAN stacks](./End_Device/Building_Blocks_Stacks.md) - user firmware + LoRaWAN stack + LoRa radio · LoRaMac-node, LMIC

### Four architectures

- [MCU + transceiver](./End_Device/Arch_MCU_Transceiver.md) - one MCU runs stack + application · SPI · P-NUCLEO-LRWAN1
- [Standalone LoRaWAN module](./End_Device/Arch_Standalone_Module.md) - MCU + radio in one module · Murata CMWX1ZZABZ · B-L072Z-LRWAN1
- [MCU + LoRaWAN module (AT commands)](./End_Device/Arch_MCU_Module.md) - any MCU, even 8-bit · serial AT commands · two MCUs
- [Wireless MCU (STM32WL)](./End_Device/Arch_Wireless_MCU.md) - radio on the same die · single or dual core · best cost, power, footprint
- [Comparing the four](./End_Device/Architecture_Comparison.md) - Table 29: footprint, cost, code complexity

### Practice

- [DEV exercises](./End_Device/Self_Test/DEV_Exercises.md)
- [🃏 DEV flash cards](../LoRaWAN-Flash_Cards/DEV-SelfTest-Questions.md)
