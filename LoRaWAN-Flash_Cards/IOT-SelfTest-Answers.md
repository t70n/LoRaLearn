# Subject 1 — Self-Test Answers: IoT, LPWAN & Medium Sharing

*Questions: [IOT-SelfTest-Questions.md](IOT-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. Why LPWAN Exists
📖 Review: [IoT, M2M & the IoT end-device](../LoRaWAN-Mind_Map/IoT_LPWAN/IoT_and_M2M.md) · [Range × bandwidth × power](../LoRaWAN-Mind_Map/IoT_LPWAN/Wireless_Protocols_LPWAN.md)

### IOT-ST-01
Wi-Fi does not reach far enough, and cellular radios are built for high throughput and use far too much energy for a device that must last years on a small battery. The sensor only sends a few bytes now and then: it needs **range and low energy**, not bandwidth.

### IOT-ST-02
It gives up **bandwidth** to gain **long range** and **very low power consumption**: a few bytes, a few times an hour, over kilometres, for years on a battery.

### IOT-ST-03
Both mean machines exchanging data **without human intervention**. M2M grew up in industry; the IoT is the same idea widened to everyday uses such as buildings, cities and consumer products.

### IOT-ST-04
**Low power** (it runs for years on a battery), **low computing power** (a small microcontroller is enough and uses less energy), **small size** (it fits inside a product), **low price** (it is deployed by the thousands). On top of that, it must communicate wirelessly.

### IOT-ST-05
It hides **power consumption** and cost. NFC looks like the worst technology on such a chart, yet it works **without any battery**. For a battery-powered device, the missing axis is often the deciding one.

### IOT-ST-06
Cellular LPWANs run in an operator's **licensed spectrum**: you need a subscription, and coverage is the operator's. LoRaWAN runs in **licence-free bands**: anyone can install a gateway and build a network, but the band is shared and airtime is restricted.

### IOT-ST-07
(a) **LPWAN**: tiny data, long range, deep indoor, decade-long battery. (b) **Wi-Fi or 4G/5G**: video needs high bandwidth and mains power is available. (c) **Bluetooth**: the phone is close by and the energy budget is small.

### IOT-ST-08
Range is not the constraint: video needs at least hundreds of kbps continuously, while LoRaWAN offers at most a few kbps and restricts airtime. It could carry **alarms or status messages** from the cameras, not the video.

---

## 2. Radio Bands
📖 Review: [Free (ISM) frequency bands](../LoRaWAN-Mind_Map/IoT_LPWAN/ISM_Frequency_Bands.md) · [Regional Parameters](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Regional_Parameters.md)

### IOT-ST-09
Anyone may transmit in it **without authorization or fee**. The catch: you share it with everyone else, you have no protection against interference, and rules still limit transmit power and airtime.

### IOT-ST-10
Without them, a single device could occupy the band and drown out the others. The limits are what make **fair sharing** possible among unrelated users.

### IOT-ST-11
**LoRa** is a modulation, so it can work in many bands. **LoRaWAN** is a network standard: for devices and gateways to interoperate, each region fixes the band and channels (868 MHz in Europe).

### IOT-ST-12
$20\log_{10}(2400/868)\approx$ **8.8 dB** saved at 868 MHz. 2.4 GHz is still attractive because the same band is licence-free **worldwide**, so one product can ship everywhere, and it allows wider channels.

---

## 3. Sharing the Medium
📖 Review: [FDM · TDM · Spread spectrum](../LoRaWAN-Mind_Map/IoT_LPWAN/Medium_Sharing.md)

### IOT-ST-13
They all use the same air, and their signals simply add up at the receiver. If the signals overlap, the receiver may decode neither: this is a **collision**.

### IOT-ST-14
**FDM**: each conversation gets its own room (frequency). **TDM**: people in one room take turns (time). **Spread spectrum**: everyone talks at once in one room, but in different languages, so each listener follows only their own.

### IOT-ST-15
A schedule needs **synchronized devices**, so they would have to listen and keep accurate clocks, which costs energy. LoRaWAN devices just transmit when they have data, and the price is that **collisions can happen**.

### IOT-ST-16
Two frames collide if they overlap in time. The longer each frame stays on the air, the larger the window in which another device can start and hit it, so collision probability grows with **airtime** and with the number of devices.

### IOT-ST-17
(a) **FDM**: choice of channel. (b) **TDM**: intermittent use of the medium, without a schedule. (c) **Spread spectrum**: same time, same channel, separated by the signal structure.

### IOT-ST-18
Adding traffic does not add capacity forever: past a certain load, collisions destroy more frames than are added. So capacity is managed through **airtime**: shorter frames (lower SF), more channels, and more gateways. Retransmitting to compensate makes the problem worse.

### IOT-ST-19
Spreading Factors are only **quasi-orthogonal**: a strong signal at one SF still disturbs a weak signal at another. And two frames at the *same* SF and channel collide. Spreading factors raise capacity, but not by a clean, whole number.

---

## 4. Spreading Codes
📖 Review: [Spreading codes (CDMA)](../LoRaWAN-Mind_Map/IoT_LPWAN/Spreading_Codes_CDMA.md) · [Chirp Spread Spectrum](../LoRaWAN-Mind_Map/LoRa_PHY/Chirp_Spread_Spectrum.md)

### IOT-ST-20
Each data bit is multiplied by a longer sequence (the code), so the transmission occupies more bandwidth than the data alone needs. The receiver multiplies by the same code to collapse it back into the original bit.

### IOT-ST-21
When a receiver multiplies the received sum by its own code, the contribution of each *other* user must **sum to zero**. That is what orthogonality guarantees: only the wanted signal survives.

### IOT-ST-22
The receiver could no longer separate them: their signals would add up along the same code. For example, if both send a 1, the despreading result is 2, which is not a valid bit.

### IOT-ST-23
It spreads with **chirps**, whose shape depends on the Spreading Factor. All devices use the same few SFs, so nothing has to be assigned or coordinated: a big advantage for simple devices that are never synchronized.

### IOT-ST-24
Element by element: `1 −1 −1 1`, whose sum is **0** → orthogonal. A code times itself gives `1 1 1 1`, whose sum is **4**, the code length. That is why the receiver divides the sum by 4 to get the bit back.

### IOT-ST-25
Sum: `1 −1 1 −1` + `0 0 0 0` + `1 −1 −1 1` = **`2 −2 0 0`**. User 3 multiplies by its code: `2 2 0 0`, sum 4, divided by 4 = **1** ✓, as sent.

### IOT-ST-26
Sum: `0 0 0 0` + `1 1 −1 −1` + `1 −1 −1 1` = **`2 0 −2 0`**. User 1 multiplies by `1 −1 1 −1`: `2 0 −2 0`, sum 0, divided by 4 = **0** ✓. The other users' signals cancelled out.

---

## 5. Multiple Choice
📖 Review: [IOT Overview](../LoRaWAN-Mind_Map/IoT_LPWAN/IOT_Overview.md)

### IOT-MC-01
**Key:** A T · B F · C T · D T
- **A, C, D — True.** These are the defining constraints of an IoT device.
- **B — False.** Most IoT devices send very little data; energy matters far more than bandwidth.

### IOT-MC-02
**Key:** A T · B F · C F · D T
- **A — True.** This is FDM.
- **B — False.** Devices are not synchronized, so collisions can occur.
- **C — False.** Transmissions must be intermittent.
- **D — True.** Spread spectrum allows it.

### IOT-MC-03
**Key:** A T · B F · C T · D T
- **A — True.** No authorization and no fee.
- **B — False.** Power and airtime limits still apply.
- **C — True.** The band is shared and offers no protection.
- **D — True.** The modulation works in several bands; the network standard fixes one per region.
