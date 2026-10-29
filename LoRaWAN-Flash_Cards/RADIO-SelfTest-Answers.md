# Subject 2 — Self-Test Answers: Radio Fundamentals

*Questions: [RADIO-SelfTest-Questions.md](RADIO-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful. All numbers re-computed.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. Decibels
📖 Review: [RADIO Overview](../LoRaWAN-Mind_Map/Radio/RADIO_Overview.md) · [Decibels: dB & dBm](../LoRaWAN-Mind_Map/Radio/Decibels_dB_dBm.md)

### RADIO-ST-01
$\text{ratio (dB)} = 10\log_{10}(P_R/P_T)$. **Negative = attenuation**, **positive = gain** [p.16][b16].

### RADIO-ST-02
+10 dB = **×10** · +3 dB ≈ **×2** · 0 dB = **equality** · −3 dB ≈ **÷2** · −10 dB = **÷10** (Table 8) [p.16][b16].

### RADIO-ST-03
Power ratios range from ≈ 1 (cable) to very large (amplifier) or tiny ("a billionth of a billionth" in the air), and a chain of blocks would need **multiplications**. In dB the numbers stay readable and a chain becomes **sums and differences** [p.16][b16].

### RADIO-ST-04
The power **relative to 1 mW**: $P_{dBm}=10\log_{10}(P_W/0.001)$. **0 dBm = 1 mW** [p.17][b17].

### RADIO-ST-05
$10^{-6/10}\approx$ **0.25** → an **attenuation** (negative dB, ratio < 1) [p.17][b17]. Mental check: −3 dB −3 dB = ÷2 ÷2.

### RADIO-ST-06
2 W = 1 mW × 10 × 10 × 10 × 2 → 0 + 10 + 10 + 10 + 3 = **33 dBm** [p.17][b17].

### RADIO-ST-07
A dB value is a **ratio**: adding it to an absolute power (dBm) applies a gain. Two **absolute** powers must be added in **mW**: 13 dBm ≈ 20 mW, 10 dBm = 10 mW → 30 mW ≈ **14.8 dBm**.
**Trap:** 13 + 10 = "23 dBm" (200 mW) is wrong.

---

## 2. Receiving a Signal
📖 Review: [RSSI, sensitivity & SNR](../LoRaWAN-Mind_Map/Radio/RSSI_SNR_Sensitivity.md)

### RADIO-ST-08
- **RSSI**: the **received power** $P_R$.
- **Sensitivity**: the **minimum** $P_R$ (minimum RSSI) needed to retrieve the signal.
- **SNR**: ratio of the received power to the **noise** power, $P_R/P_N$.

All in dB/dBm [p.18][b18].

### RADIO-ST-09
(1) **RSSI > sensitivity** of the receiver; (2) **SNR above the minimum** the demodulator can handle [p.18][b18].

### RADIO-ST-10
Very **high** received power and a very **good** SNR: the device was **a few metres** from the gateway [p.18][b18]. A far device shows an RSSI near −120 dBm and a negative SNR.

### RADIO-ST-11
**Increase PT** — capped at **14 dBm (25 mW)** in the 868 MHz band — or **improve the receiver's sensitivity**, which is what LoRa chip designers do [p.18][b18].

### RADIO-ST-24
**−137 dBm**: a more negative sensitivity means the receiver can decode **weaker** signals (here 14 dB weaker, ≈ 25 × less power) [p.71][b71].

---

## 3. Link Budget and Range
📖 Review: [Link budget](../LoRaWAN-Mind_Map/Radio/Link_Budget.md) · [Path loss & range](../LoRaWAN-Mind_Map/Radio/Path_Loss_Range.md)

### RADIO-ST-12
**Link budget = PT − sensitivity**: the loss the link can absorb before the signal is lost. **LoRa ≈ 157 dB**, **LTE ≈ 130 dB** [p.18–19][b18].

### RADIO-ST-13
13 + 2 − 60 + 2 = **−43 dBm** > −80 dBm → **received**. Link budget = 13 − (−80) = **93 dB** [p.18–19][b18].

### RADIO-ST-14
$\text{Loss} = 10\log_{10}(D^2\cdot F^2\cdot1755)$ with **D in km** and **F in MHz** [p.19][b19].

### RADIO-ST-15
$D=\sqrt{10^{15.7}/(1755\cdot868^2)}\approx$ **1,946 km** [p.19][b19]. It assumes **free space** and the **whole budget spent in the air**: obstacles, terrain, the Earth's curvature and the need for a margin make real ranges far shorter.

### RADIO-ST-16
**832 km**, April 2020, in **EU868** with **25 mW / 14 dBm** (the legal maximum), by Thomas Telkamp's team [p.19][b19].

### RADIO-ST-17
Loss ∝ D², so ×2 distance = $10\log_{10}4\approx$ **+6 dB** (and ×10 distance = +20 dB) [p.19][b19].

---

## 4. Datasheet and Spreading Factor
📖 Review: [SX1262 features & SF–SNR table](../LoRaWAN-Mind_Map/Radio/Transceiver_Datasheet.md) · [Power, SF & range](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Power_Range_Tradeoff.md)

### RADIO-ST-18
Any four of: LoRa **and FSK** modem · **170 dB** maximum link budget · **+22 dBm** or +15 dBm high-efficiency PA · **4.6 mA** RX current · integrated DC-DC and LDO · up to **62.5 kbps LoRa** / 300 kbps FSK · sensitivity down to **−148 dBm** [p.20][b20].

### RADIO-ST-19
22 dBm − (−148 dBm) = **170 dB**. Europe caps PT at **14 dBm** → 14 + 148 = **162 dB** [p.20][b20].

### RADIO-ST-20
SF7: **−7.5 dB** · SF8: **−10 dB** · SF12: **−20 dB** (2.5 dB per SF step, Table 10) [p.20][b20].

### RADIO-ST-21
The **noise is 100 times stronger** than the signal (−20 dB), and the demodulator still recovers it; at SF8 (−10 dB) the noise is 10 times stronger [p.20][b20].

### RADIO-ST-22
The **chips per symbol double** at each SF step ($2^{SF}$: 128 at SF7 … 4,096 at SF12) → **longer transmissions**, **lower bit rate** [p.20][b20].

### RADIO-ST-23
SF7: **−123 dBm** · SF12: **−137 dBm** (from the LoRa modem calculator, Table 21) [p.71][b71].

### RADIO-ST-25
⭐ $S=-174+10\log_{10}(125\,000)+NF+SNR_{min}\approx-174+51+6-20=$ **−137 dBm** — matching Table 21.

### RADIO-ST-26
⭐ −148 dBm is reached with the **narrowest bandwidth** (7.8 kHz) at SF12: $10\log_{10}(125/7.8)\approx12$ dB less noise than at 125 kHz, i.e. ≈ −149 dBm. Table 21 is for **125 kHz**.

### RADIO-ST-27
⭐ **ERP vs EIRP**: the limit is **14 dBm ERP**, i.e. ≈ **16 dBm EIRP** (EIRP = ERP + 2.15 dB, the gain of a half-wave dipole). The LoRaWAN Regional Parameters use **MaxEIRP = 16 dBm** for EU868; the book quotes the 14 dBm (25 mW) form [p.18][b18].

---

## 5. Multiple Choice
📖 Review: [RADIO Overview](../LoRaWAN-Mind_Map/Radio/RADIO_Overview.md)

### RADIO-MC-01
**Key:** A T · B F · C T · D T
- **A, C — True.** Tables 8–9 [p.16–17][b16].
- **B — False.** +3 dB ≈ **×2**.
- **D — True.** 20 dBm = 10 × 10 × 1 mW = 100 mW.

### RADIO-MC-02
**Key:** A F · B T · C T · D F
- **A — False.** The **SNR** must also stay above its threshold [p.18][b18].
- **B — True.** Down to −20 dB at SF12 [p.20][b20].
- **C — True.** Definition [p.18][b18].
- **D — False.** Link budget = PT − **sensitivity** [p.19][b19].

### RADIO-MC-03
**Key:** A T · B T · C F · D T
- **A — True.** Table 10 [p.20][b20].
- **B — True.** 4,096 / 128 = 32.
- **C — False.** The bandwidth stays 125 kHz; the symbol gets **longer**.
- **D — True.** −123 → −137 dBm [p.71][b71].

<!-- refs:start -->

[b16]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=16 "Book, PDF p.16"
[b17]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=17 "Book, PDF p.17"
[b18]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=18 "Book, PDF p.18"
[b19]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=19 "Book, PDF p.19"
[b20]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=20 "Book, PDF p.20"
[b71]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=71 "Book, PDF p.71"

<!-- refs:end -->
