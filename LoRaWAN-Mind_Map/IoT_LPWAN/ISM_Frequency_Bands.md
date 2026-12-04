# Free (ISM) Frequency Bands

*IOT · Book §1.1.3 · [p.11–12][b11] · 🎯 Core*

> **In one sentence:** In Europe some bands are **free to use** — **no authorization** and **free of charge** — and LoRaWAN uses only one of them: **868 MHz**.

## Free bands in Europe (Table 1 · [p.12][b12])

| Band | Examples of protocols |
|---|---|
| **13.56 MHz** | RFID, NFC |
| **433 MHz** | walkie-talkie, remote control, **LoRa** |
| **868 MHz** | Sigfox, **LoRa** → **LoRaWAN (EU868)** |
| **2.4 GHz** | Wi-Fi, Bluetooth, Zigbee, **LoRa** |
| **5 GHz** | Wi-Fi |

- **LoRa** (the modulation) can use **433 MHz, 868 MHz or 2.4 GHz** in Europe.
- **LoRaWAN** (the network protocol) uses **only the 868 MHz band** in Europe ([p.12][b12]).
- The European 868 MHz band used by LoRaWAN spans **863 – 870 MHz** ([§4.8.3 p.70][b70]).

## What "free" does **not** mean
- Free ≠ unregulated: the band comes with a **maximum transmit power** (**14 dBm = 25 mW** for LoRaWAN devices, [p.18][b18]) and a **duty cycle** (**1 %** per sub-band, [p.30–31][b30]).

## ⚠️ Traps
- "LoRa in Europe uses 868 MHz" is **too narrow** (LoRa can use 433 MHz and 2.4 GHz); "**LoRaWAN** in Europe uses 868 MHz" is right.
- A **channel** is a frequency **inside** a band (e.g. 868.1 MHz inside 863–870 MHz).

## 🚀 Beyond the book
- Each region has its own ISM plan, defined in the LoRaWAN **Regional Parameters**: **EU868**, **US915** (902–928 MHz, no duty cycle but a 400 ms dwell time), **AU915**, **AS923**, **IN865**, **KR920**, **CN470**, **EU433**, **RU864**, and **ISM2400** (worldwide 2.4 GHz). → [Regional Parameters](../LoRaWAN_MAC/Regional_Parameters.md)
- In EU868 the **869.4 – 869.65 MHz** sub-band allows **10 % duty cycle and 500 mW ERP**; that is why the default **RX2 downlink frequency 869.525 MHz** sits there ([Channels](../LoRaWAN_MAC/Channels_Frequency_Plans.md)).

## 🔗 Links
- ← [Range × bandwidth × power](./Wireless_Protocols_LPWAN.md) · → [FDM · TDM · Spread spectrum](./Medium_Sharing.md)

<!-- refs:start -->

[b11]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=11 "Book, PDF p.11"
[b12]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=12 "Book, PDF p.12"
[b18]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"
[b30]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"
[b70]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=70 "Book, PDF p.70"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **1 · IoT & LPWAN (Ch. 1)** › Choosing a wireless technology · sheet 5/8  
⬅️ [Range × bandwidth × power: where LPWAN sits](Wireless_Protocols_LPWAN.md) · 🗺️ [IOT Overview](IOT_Overview.md) · ➡️ [FDM · TDM · Spread spectrum](Medium_Sharing.md)
<!-- nav:end -->
