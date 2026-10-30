# Subject 3 — Self-Test Answers: LoRa Modulation (PHY)

*Questions: [LORA-SelfTest-Questions.md](LORA-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. Chirps and Symbols
📖 Review: [Chirp Spread Spectrum](../LoRaWAN-Mind_Map/LoRa_PHY/Chirp_Spread_Spectrum.md) · [Symbols & Spreading Factor](../LoRaWAN-Mind_Map/LoRa_PHY/Symbols_Spreading_Factor.md)

### LORA-ST-01
A signal whose frequency **sweeps** steadily across the whole channel bandwidth, from the bottom edge to the top edge. All the energy of the transmission is spread over that band.

### LORA-ST-02
The information is in **where the sweep starts**. Each possible starting frequency is one symbol value; the chirp wraps around at the top of the band and continues from the bottom.

### LORA-ST-03
A fixed tone sits at one frequency, so an interferer there destroys it. A chirp visits the whole band: the interferer touches it only briefly, and the receiver gathers all the chirp's energy into one peak while the interferer stays spread out.

### LORA-ST-04
**Bandwidth unchanged**, **duration doubled**, **sweep speed halved**. The same band is covered twice as slowly.
**Trap:** a higher SF does not take more spectrum, it takes more time.

### LORA-ST-05
Each symbol carries **SF bits**, and SF bits can take $2^{SF}$ combinations. Each combination needs its own distinguishable starting frequency.

### LORA-ST-06
Center ± half the bandwidth: 868.1 MHz ∓ 62.5 kHz → **868.0375 MHz to 868.1625 MHz**.

### LORA-ST-07
4 symbols share 125 kHz, so the step is **31.25 kHz**: **868.0375, 868.06875, 868.1 and 868.13125 MHz**, for bits 00, 01, 10 and 11.

---

## 2. Speed
📖 Review: [Symbol time & bit rate](../LoRaWAN-Mind_Map/LoRa_PHY/Symbol_Time_Bit_Rate.md) · [Coding Rate](../LoRaWAN-Mind_Map/LoRa_PHY/Coding_Rate.md)

### LORA-ST-08
Bits per symbol grow slowly (12 vs 7), while symbol time **doubles at every step** (32 times longer). The time wins, so the bit rate falls by a factor of about 19.

### LORA-ST-09
Symbol time **halves**, bit rate **doubles**, and sensitivity **worsens by about 3 dB**, since the receiver collects twice as much noise.

### LORA-ST-10
It adds **redundant bits** so the receiver can detect and correct errors. The cost is airtime: at 4/5, five bits are sent for every four useful bits.

### LORA-ST-11
A **higher SF** helps when the signal is **too weak**: it lowers the SNR needed. A **higher coding rate** helps against **short bursts of interference**, repairing damaged bits, but it does not make a weak signal decodable.

### LORA-ST-12
SF7: 128 / 125 kHz = **1.024 ms**, 7 / 1.024 ms ≈ **6.8 kbps**. SF12: 4096 / 125 kHz = **32.768 ms**, 12 / 32.768 ms ≈ **366 bps**.

### LORA-ST-13
Multiply by 4/5: 6,836 × 0.8 ≈ **5.5 kbps** and 366 × 0.8 ≈ **293 bps**.

---

## 3. Time on Air
📖 Review: [Time on Air](../LoRaWAN-Mind_Map/LoRa_PHY/Time_on_Air.md) · [Throughput chain](../LoRaWAN-Mind_Map/LoRa_PHY/Throughput_Chain.md)

### LORA-ST-14
It is how long one frame occupies the channel. It drives nearly everything: **battery use**, **regulatory airtime limits**, **collision risk** and **network capacity**.

### LORA-ST-15
The frame also carries a **preamble**, a header and a CRC, and it is sent in whole symbols. For a small payload, this overhead can take longer than the data itself.

### LORA-ST-16
The receiver doesn't know when a frame will arrive. The preamble is a known pattern that lets it **detect the frame and synchronize** with it before the data starts.

### LORA-ST-17
They are the LoRaWAN fields: **device address, control flags, frame counter, port, message type and integrity code**. Without them, the network couldn't tell who sent the frame, whether it is genuine, or whether it is a replay.

### LORA-ST-18
Each SF12 symbol carries more bits, so the same payload needs **fewer symbols** (about 35 instead of 45). The preamble, though, stays the same number of symbols.

### LORA-ST-19
$(112-28+44)/28=4.57$, rounded up to 5, times 5 = 25. $n=12.25+8+25=$ **45.25** symbols, times 1.024 ms = **46.3 ms**.

### LORA-ST-20
Ten frames: **463 ms** of airtime; one frame: **61.7 ms**, about 7.5 times less. Because the overhead is fixed per frame, **grouping readings** saves airtime, energy and collisions, at the cost of delay.

### LORA-ST-21
8 bits / 46.3 ms ≈ **173 bps** and 8 bits / 1,155 ms ≈ **7 bps**. The overhead of each frame takes most of the airtime, and tiny payloads pay for it fully.

---

## 4. Airtime Limits
📖 Review: [Duty cycle & fair use](../LoRaWAN-Mind_Map/LoRa_PHY/Duty_Cycle_Fair_Use.md)

### LORA-ST-22
The fraction of time a device may transmit. A 1 % limit means that after transmitting for 1, it stays quiet for 99. It keeps any one device from occupying a shared band.

### LORA-ST-23
First, the frame itself lasts longer; second, the **mandatory silence is proportional to it**. An SF12 device can therefore send far fewer frames per hour than an SF7 device.

### LORA-ST-24
If the other channel belongs to a **different sub-band**, it has its own separate allowance. Hopping across sub-bands increases what a device may send.

### LORA-ST-25
The duty cycle is **the law** for that band, applying to every transmitter. A fair-use policy is a **rule of one network** to share its capacity, often tighter, and it doesn't exist on your own private network.

### LORA-ST-26
99 × 46.3 ms ≈ **4.6 s**, and 99 × 1.155 s ≈ **114 s**.

### LORA-ST-27
46.3 ms frames need a period of at least ≈ 4.6 s: **yes**. 1,155 ms frames need ≈ 115 s: **no**. The same application is legal at a low SF and illegal at a high one.

### LORA-ST-28
30 / 0.0463 ≈ **647** frames, and 30 / 1.155 ≈ **25** frames.
**Trap:** the limit is on **airtime**, not on the number of messages.

---

## 5. Inside the Modem
📖 Review: [Modulation & demodulation](../LoRaWAN-Mind_Map/LoRa_PHY/Modulation_Demodulation.md)

### LORA-ST-29
The opposite sweeps **cancel**: what remains is a **constant frequency** that depends on where the chirp started. A complicated sweep becomes a simple tone.

### LORA-ST-30
The FFT shows which frequency is present, which directly gives the symbol value. All the symbol's energy lands in **one bin**, while noise stays spread across all the bins, so the peak stands out even below the noise.

### LORA-ST-31
At SF11 and SF12, **low-data-rate optimization** is enabled: for robustness, each symbol carries **SF − 2** bits. $10\cdot125000/4096\cdot4/5\approx$ **244 bps**.

### LORA-ST-32
With symbols longer than about 16 ms, cheap oscillators drift noticeably during a single symbol. Carrying fewer bits per symbol makes decoding tolerant of that drift, but more symbols are needed, so **airtime grows**.

### LORA-ST-33
The two chirps carry a **sync word**, which separates public and private networks. **Inverted chirps** on downlink mean devices don't hear each other's uplinks and gateways don't hear each other's downlinks, which reduces false detections.

---

## 6. Energy
📖 Review: [Energy consumption](../LoRaWAN-Mind_Map/LoRa_PHY/Energy_Consumption.md) · [Power, SF & range](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Power_Range_Tradeoff.md)

### LORA-ST-34
How long the radio stays on (**Time on Air**, so SF and payload), how much **power** it transmits, retransmissions and acknowledgments, and the **standby current** between messages.

### LORA-ST-35
Each one requires receiving a reply, and when an acknowledgment is lost, **the whole frame is sent again**. On a poor link, this can multiply the energy spent.

### LORA-ST-36
Both reduce **range**, so the device may stop reaching the gateway. It is safe only when the link has **margin**, which is why measured RSSI and SNR, or ADR, guide the choice.

### LORA-ST-37
Energy = power × time, so 1,155 / 46.3 ≈ **25 times** more.

### LORA-ST-38
SF12: 4 × 40 mA × 1.2 s ≈ 0.053 mAh per hour, plus 0.002 for sleep → **≈ 4 years**. SF7: 0.0022 + 0.002 mAh per hour → **≈ 54 years** in theory: the battery's own ageing would then be the limit. Spreading Factor can decide a device's lifetime.

---

## 7. Multiple Choice
📖 Review: [LORA Overview](../LoRaWAN-Mind_Map/LoRa_PHY/LORA_Overview.md)

### LORA-MC-01
**Key:** A F · B T · C T · D T
- **A — False.** The bandwidth stays the same; the chirp lasts longer.
- **B, C — True.** $T_{sym}=2^{SF}/BW$.
- **D — True.** All symbols are the same chirp, shifted.

### LORA-MC-02
**Key:** A T · B F · C T · D T
- **A, C, D — True.** All follow from a shorter time on air.
- **B — False.** It is the reverse: a lower SF needs a stronger signal.

### LORA-MC-03
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** Frames at a high SF use up the allowance much faster.

### LORA-MC-04
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** The SNR threshold depends on the SF; coding repairs damaged bits.
