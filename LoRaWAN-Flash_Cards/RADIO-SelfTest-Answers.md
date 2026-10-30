# Subject 2 — Self-Test Answers: Radio Fundamentals

*Questions: [RADIO-SelfTest-Questions.md](RADIO-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. Thinking in Decibels
📖 Review: [Decibels: dB & dBm](../LoRaWAN-Mind_Map/Radio/Decibels_dB_dBm.md)

### RADIO-ST-01
Radio powers span an enormous range, from watts down to tiny fractions of a picowatt, and a chain of gains and losses would need multiplications. In decibels the numbers stay readable and a chain becomes simple **additions and subtractions**.

### RADIO-ST-02
**dB** is a **ratio** between two powers (a gain or a loss). **dBm** is an **absolute power**, measured against 1 mW: 0 dBm = 1 mW.

### RADIO-ST-03
A dB value is a ratio, so adding it applies a gain to a power. Two absolute powers must be added in **milliwatts**: 13 dBm ≈ 20 mW and 10 dBm = 10 mW, so 30 mW ≈ **14.8 dBm**.
**Trap:** 23 dBm would be 200 mW, far too much.

### RADIO-ST-04
**−3 dB**. Range is not halved: free-space loss grows with the square of the distance, so range drops by $\sqrt{2}$, to about **71 %**.

### RADIO-ST-05
−6 dB = −3 dB −3 dB = ÷2 ÷2 = **a quarter** of the power.

### RADIO-ST-06
2 W = 1 mW × 10 × 10 × 10 × 2 → 10 + 10 + 10 + 3 = **33 dBm**. 25 mW = 100 mW ÷ 4 → 20 − 6 = **14 dBm**.

### RADIO-ST-07
−110 − 3 + 20 = **−93 dBm**. Decibels turn the multiplication of gains into a sum.

---

## 2. Receiving a Signal
📖 Review: [RSSI, sensitivity & SNR](../LoRaWAN-Mind_Map/Radio/RSSI_SNR_Sensitivity.md)

### RADIO-ST-08
**RSSI** is how much power actually arrives. **Sensitivity** is the weakest power the receiver can still use. **SNR** compares the received signal with the noise around it.

### RADIO-ST-09
The signal must also stand out from the noise: **SNR** must stay above what the demodulator can handle. A strong signal can still fail next to a powerful interferer, which raises the noise level around it.

### RADIO-ST-10
The noise is **stronger** than the signal. Most radio systems fail there, but LoRa's spreading collects the signal's energy over a long symbol, so it can decode well below the noise.

### RADIO-ST-11
**−137 dBm**: the more negative, the weaker the signal it can use. The gap of 14 dB means it can work with about **25 times less** power.

### RADIO-ST-12
**A** is very close, with a strong, clean signal and plenty of margin: it could use a faster setting and less power. **B** is at the edge of coverage, below the noise: only a high Spreading Factor keeps it connected.

### RADIO-ST-13
Thermal noise is spread evenly over frequency, so a receiver that opens a wider window collects more of it: doubling the bandwidth adds **3 dB** of noise. This is why narrow channels help sensitivity.

---

## 3. Link Budget and Range
📖 Review: [Link budget](../LoRaWAN-Mind_Map/Radio/Link_Budget.md) · [Path loss & range](../LoRaWAN-Mind_Map/Radio/Path_Loss_Range.md)

### RADIO-ST-14
It is the total **loss you can afford**: transmit power minus receiver sensitivity. Every obstacle, wall and kilometre "spends" some of it, and antenna gains add a little back. When the budget is spent, the signal is lost.

### RADIO-ST-15
By improving **sensitivity**: decoding weaker signals. LoRa does this by trading bit rate for robustness, sending more slowly so that each bit collects more energy.

### RADIO-ST-16
It grows with the **square of the distance** and the **square of the frequency**: doubling either one adds about **6 dB** of loss.

### RADIO-ST-17
13 + 2 − 60 + 2 = **−43 dBm**, well above −80 dBm, so the link works with **37 dB** of margin. Link budget: 13 − (−80) = **93 dB**.

### RADIO-ST-18
Loss grows with D², so ×2 distance = $10\log_{10}4\approx$ **+6 dB**, and ×10 distance = **+20 dB**.

### RADIO-ST-19
Budget 151 dB − 20 − 10 = **121 dB** available for the path. $20\log_{10}D=121-58.8-32.44\approx29.8$, so $D\approx$ **31 km**. Real terrain usually gives far less.

### RADIO-ST-20
The formula assumes **empty space** with the whole budget spent on distance. On the ground, buildings, hills, trees and the Earth's curvature add loss, and the path must stay clear of obstacles. Very long records need line of sight from high altitude.

### RADIO-ST-21
Walls and terrain can cost **tens of dB**, which dwarfs the few dB you might gain in power. A clear, high location saves more budget than any setting.

### RADIO-ST-22
Noise floor: −174 + 10·log10(125,000) ≈ −123 dBm; with the noise figure, −117 dBm. Subtract the 20 dB the demodulator can dig below it: **≈ −137 dBm**.

### RADIO-ST-23
A narrower bandwidth means much **longer symbols**, so far more airtime and energy, and it demands very accurate oscillators, which cheap devices lack. The improvement is real, but not worth the cost for a network.

### RADIO-ST-24
They use different references. **ERP** is measured against a half-wave dipole, **EIRP** against an ideal isotropic antenna, and a dipole has 2.15 dB of gain. So 14 dBm ERP ≈ **16 dBm EIRP**.

---

## 4. Spreading Factor and Robustness
📖 Review: [SX1262 features & SF–SNR table](../LoRaWAN-Mind_Map/Radio/Transceiver_Datasheet.md) · [Power, SF & range](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Power_Range_Tradeoff.md)

### RADIO-ST-25
It lets the receiver decode **weaker signals, further below the noise**. It costs **time**: each step doubles the symbol duration, so the bit rate falls and airtime grows.

### RADIO-ST-26
The receiver accumulates the signal's energy over the whole symbol, while random noise does not add up in the same way. More time per symbol means more energy per bit, so a higher peak above the noise.

### RADIO-ST-27
Limits: SF8 −10, SF9 −12.5, SF10 −15, SF11 −17.5, SF12 −20 dB. So **SF10, SF11 and SF12**. SF9 falls just 0.5 dB short.

### RADIO-ST-28
Regulation caps output at about 14 dBm → 14 + 148 = **162 dB**. Also, −148 dBm needs the narrowest bandwidth; at the 125 kHz LoRaWAN uses, sensitivity is closer to −137 dBm, for about **151 dB**.

---

## 5. Multiple Choice
📖 Review: [RADIO Overview](../LoRaWAN-Mind_Map/Radio/RADIO_Overview.md)

### RADIO-MC-01
**Key:** A T · B F · C T · D T
- **A, C, D — True.** Direct from the definitions.
- **B — False.** +3 dB multiplies by about **2**.

### RADIO-MC-02
**Key:** A F · B T · C T · D F
- **A — False.** The SNR must also stay above its threshold.
- **B — True.** That is the purpose of spreading.
- **C — True.** The receiver can use weaker signals.
- **D — False.** It compares the transmit power with the **sensitivity**.

### RADIO-MC-03
**Key:** A T · B T · C F · D T
- **A — True.** About 12.5 dB lower.
- **B — True.** $2^5=32$.
- **C — False.** The bandwidth stays the same; only the time grows.
- **D — True.** About 14 dB.
