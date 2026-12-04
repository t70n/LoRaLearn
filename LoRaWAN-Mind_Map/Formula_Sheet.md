# Formula Sheet & Numbers to Remember

*All formulas of the book, with the page where they appear · every value re-computed (BW 125 kHz, CR 4/5, preamble 8, EU868 unless stated)*

## Radio (Ch. 2)

| Formula | Use | Book |
|---|---|---|
| $G_{dB}=10\log_{10}(P_R/P_T)$ · $P_R/P_T=10^{G_{dB}/10}$ | gain/attenuation in dB | [p.16][b16] |
| $P_{dBm}=10\log_{10}(P_W/0.001)$ · $P_W=0.001\cdot10^{P_{dBm}/10}$ | absolute power | [p.17][b17] |
| $P_R=P_T+G_{T}-L+G_{R}$ | received power (RSSI) | [p.18][b18] |
| received ⇔ $P_R>$ sensitivity **and** SNR > SNR$_{min}$ | reception | [p.18][b18] |
| link budget $=P_T-$ sensitivity | max affordable loss | [p.18–19][b18] |
| $L=10\log_{10}(D^2F^2\cdot1755)$ (km, MHz) $=20\log D+20\log F+32.44$ | free-space loss | [p.19][b19] |
| $D=\sqrt{10^{L/10}/(1755F^2)}$ | theoretical range | [p.19][b19] |
| ⭐ $S=-174+10\log_{10}BW+NF+SNR_{min}$ | sensitivity from first principles | beyond |

## LoRa PHY (Ch. 3)

| Formula | Use | Book |
|---|---|---|
| $f=F_{ch}\pm BW/2$ | chirp limits | [p.21][b21] |
| bits/symbol $=SF$ · symbols $=2^{SF}$ · step $=BW/2^{SF}$ | symbols | [p.22][b22] |
| $T_{sym}=2^{SF}/BW$ · $F_{sym}=BW/2^{SF}$ | symbol time, rate | [p.24][b24] |
| $R_b=SF\cdot BW/2^{SF}$ · $\times\,4/(4+CR)$ | bit rate | [p.25–26][b25] |
| $ToA=n_{sym}\cdot T_{sym}$ | Time on Air | [p.24–25][b24] |
| $n_{sym}=(n_{pre}+4.25)+8+\max\left(\left\lceil\frac{8PL-4SF+28+16-20H}{4(SF-2DE)}\right\rceil(CR+4),0\right)$ | symbols per frame | [p.31][b31] |
| off-time $\ge 99\times ToA$ | 1 % duty cycle (per sub-band) | [p.30][b30] |
| user rate $=8N/ToA$ · with duty cycle $\div100$ | real throughput | [p.30][b30] |

## LoRaWAN (Ch. 4, 6)

| Relation | Use | Book |
|---|---|---|
| $P = 1 + M + 4$, $M = 7 + \lvert FOpts\rvert + 1 + N$ → $P=N+13$ | frame sizes | [p.79][b79] |
| DR0…DR5 = SF12…SF7 (125 kHz), DR6 = SF7/250 kHz | data rates | [p.65][b65] |
| RX1 = uplink + 1 s (uplink settings) · RX2 = + 2 s (fixed) · Join-Accept 5 s / 6 s | class A timing | [p.46][b46], [p.54][b54] |
| uplink accepted ⇔ FCnt > last FCnt | replay protection | [p.56][b56] |
| Base64: 6 bits/char, output length multiple of 4 | encoding | [p.87–88][b87] |

## The book's numbers, verified ✅

| Quantity | Value |
|---|---|
| −6 dB · 2 W · 14 dBm | ×0.25 · 33 dBm · 25 mW |
| Link budget: exercise · LoRa · LTE · SX1262 · SX1262 EU | 93 dB · 157 dB · 130 dB · 170 dB · 162 dB |
| Range on paper: 157 dB · 170 dB · record | 1,946 km · 8,696 km · 832 km |
| Min SNR SF7…SF12 | −7.5 … −20 dB (2.5 dB/SF) |
| Sensitivity SF7…SF12 | −123 … −137 dBm |
| $T_{sym}$ SF7 … SF12 | 1.024 … 32.768 ms |
| $R_b$ SF7 / SF12 (raw · CR 4/5) | 6,836 · 5,469 bps / 366 · 293 bps |
| ToA 1-byte PHY payload SF7 / SF12 | 25.85 ms / 827.39 ms |
| ToA 14-byte LoRaWAN frame SF7 / SF12 | 46.3 ms / 1,155.1 ms |
| User rate SF7 / SF12 (· with 1 %) | 172.7 bps · 1.73 bps / 6.9 bps · 0.07 bps |
| Silence after SF7 frame | 4.58 s |
| TTN fair use | 30 s uplink/day · 10 downlinks/day → 647 (SF7) / 25 (SF12) frames |
| Max FRMPayload DR0–2 / DR3 / DR4–6 | 51 / 115 / 242 bytes |
| Preamble | 8 + 4.25 = 12.25 symbols |
| EUI · DevAddr · keys · MIC · DevNonce · JoinNonce · NetID | 8 · 4 · 16 · 4 · 2 · 3 · 3 bytes |
| Ports: MQTT · UDP PF · ChirpStack UI · InfluxDB · Grafana · Chronograf | 1883 · 1700 · 8080 · 8086 · 3000 · 8888 |
| QoS 0 / 1 / 2 frames | 1 / 2 / 4 |
| Base64 examples | 0x4869 → "SGk=" · "AA" → "QUE=" · `QNMaASYABwAP1obuUHQ=` = 14 bytes |

## 🔗 Links
← [Start here](./Start_Here.md) · → [Acronyms](./Acronyms.md) · subjects: [RADIO](./Radio/RADIO_Overview.md) · [LORA](./LoRa_PHY/LORA_Overview.md) · [WAN](./LoRaWAN_MAC/WAN_Overview.md)

<!-- refs:start -->

[b16]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=16 "Book, PDF p.16"
[b17]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=17 "Book, PDF p.17"
[b18]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"
[b19]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=19 "Book, PDF p.19"
[b21]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=21 "Book, PDF p.21"
[b22]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=22 "Book, PDF p.22"
[b24]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=24 "Book, PDF p.24"
[b25]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=25 "Book, PDF p.25"
[b30]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=30 "Book, PDF p.30"
[b31]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=31 "Book, PDF p.31"
[b46]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=46 "Book, PDF p.46"
[b54]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=54 "Book, PDF p.54"
[b56]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=56 "Book, PDF p.56"
[b65]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=65 "Book, PDF p.65"
[b79]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=79 "Book, PDF p.79"
[b87]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=87 "Book, PDF p.87"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **0 · Start here** · sheet 2/4  
⬅️ [How to use this map](Start_Here.md) · ➡️ [Acronyms A–Z](Acronyms.md)
<!-- nav:end -->
