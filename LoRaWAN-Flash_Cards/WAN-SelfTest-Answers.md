# Subject 4 — Self-Test Answers: LoRaWAN Architecture & MAC

*Questions: [WAN-SelfTest-Questions.md](WAN-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. LoRa, LoRaWAN and the Standard
📖 Review: [LoRa vs LoRaWAN](../LoRaWAN-Mind_Map/LoRaWAN_MAC/LoRa_vs_LoRaWAN.md) · [Alliance & versions](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Alliance_Versions.md) · [Regional Parameters](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Regional_Parameters.md)

### WAN-ST-01
**LoRa** is the radio technique: how bits are turned into a signal between two radios. **LoRaWAN** is the network built on top: who talks to whom, how devices are identified and secured, and how data gets from a device to a server.

### WAN-ST-02
Radio rules differ by country while the protocol logic doesn't. Keeping them apart means a **region can be added or changed without touching the protocol**.

### WAN-ST-03
It transmits on **frequencies the gateways don't listen to** (and that it may not even be allowed to use there), so nothing is received. The device and the network must share the same regional plan.

### WAN-ST-04
Versions differ in details both sides must apply identically, such as **keys, frame counters and available commands**. If they disagree, frames may fail authentication or commands may not be understood.

---

## 2. Network Architecture
📖 Review: [Network architecture](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Network_Architecture.md)

### WAN-ST-05
The **device** sends a radio frame. **Gateways** in range receive it and forward it over the Internet. The **Network Server** removes duplicates and checks it is genuine. The **Application Server** decrypts the data. The **IoT platform** stores and displays it for the user.

### WAN-ST-06
Attachment would need signalling and handovers, which cost energy. A device simply **broadcasts**, and every gateway that hears it forwards the frame. The device doesn't even need to know gateways exist.

### WAN-ST-07
It gives **diversity**: if one gateway misses the frame because of a collision or an obstacle, another may hear it. Extra gateways also let the network choose the best one for a downlink. The Network Server just discards the duplicates.

### WAN-ST-08
Devices aren't scheduled: any device may transmit at any moment, on any channel, at any SF. A gateway that listened to only one combination would miss the rest.

### WAN-ST-09
A gateway only relays frames, so a stolen or compromised gateway reveals **no user data** and can't forge frames. Gateways stay cheap and simple, and can even be run by third parties.

### WAN-ST-10
Relaying means **listening all the time**, which would drain batteries. In a star, a device only wakes to transmit, and all complexity stays in the infrastructure.

### WAN-ST-11
**Nothing.** Devices aren't tied to a gateway, so frames are simply received by the remaining gateways in range. Only devices that were heard by the failed gateway alone lose coverage.

### WAN-ST-12
The server has the **global view**: it sees every gateway's measurements for every device, and it isn't limited by battery or CPU. Devices stay cheap, simple and low-power, and the network's behaviour can evolve without touching the devices.

---

## 3. Device Classes and Downlink
📖 Review: [Classes A, B, C](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Device_Classes.md)

### WAN-ST-13
**Energy versus downlink availability.** A listens only just after sending; B also listens at scheduled moments; C listens all the time. The easier it is to reach a device, the more energy it uses.

### WAN-ST-14
Listening costs energy, and the device spends nearly all its time asleep. Right after an uplink it is already awake, and the network knows it is there and can answer.

### WAN-ST-15
The uplink has just proved that its settings work, so the first window reuses them. The second is a **fallback**: fixed, usually robust settings the network can rely on, for example if the gateway was busy during the first window.

### WAN-ST-16
The network chooses the gateway from the **last uplink**. Before any uplink it has no idea where the device is, and broadcasting from every gateway isn't an option.

### WAN-ST-17
Its extra listening slots are scheduled, so the device and the network must **share the same clock**. Beacons give the device that time reference without it having to transmit.

### WAN-ST-18
Every class B or C device keeps the class A behaviour, with its receive windows after each uplink. Extra listening is added on top, which is why all devices can start out as class A.

### WAN-ST-19
First window at **t = 1 s** on 868.3 MHz at SF10; second window at **t = 2 s** on the fixed fallback channel and data rate. If a frame for the device arrives in the first window, **the second isn't opened**.

### WAN-ST-20
(a) **A**: lowest energy, rare downlinks. (b) **C**: always listening, and power is available. (c) **B**: scheduled listening gives a predictable delay without class C's consumption.

### WAN-ST-21
Up to about **one hour**: the command waits for the next uplink. Options: uplink more often (more energy), or use **class B or C** (listening costs energy too).

### WAN-ST-22
Closer slots mean **shorter downlink delay** but **more energy**, since the device wakes more often; widely spaced slots do the opposite. The period is chosen per application. All of it depends on devices staying synchronized, which is why gateways need accurate time.

---

## 4. Confirmed and Unconfirmed Traffic
📖 Review: [Confirmed & unconfirmed frames](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Confirmed_Frames.md)

### WAN-ST-23
You **learn that it arrived**, and it can be retransmitted if it didn't. The price is more energy and, above all, consumption of the network's scarce downlink capacity.

### WAN-ST-24
Each confirmation is a **downlink**. While a gateway transmits it can't receive, and its own airtime is limited too. Many confirmed devices can degrade the network for everyone.
**Trap:** most sensor applications tolerate an occasional lost reading: the next one replaces it.

### WAN-ST-25
Reusing a frame that is being sent anyway **saves airtime**. A single bit can confirm reception and share the frame with data.

### WAN-ST-26
A class A device receives one downlink per uplink, so a queue could take a long time to drain. Only the device knows what it can afford, so **it decides** whether to spend the energy on extra uplinks.

### WAN-ST-27
Downlink 1 confirms **uplink 2**; uplink 3 confirms **downlink 1**; downlink 2 confirms **uplink 3** and exists only for that. Four frames carry two exchanges: confirmed traffic should stay **the exception**.

### WAN-ST-28
100 ACKs per minute × 0.15 s = 15 s per minute, about **25 %**. During that time the gateway **hears nothing on any channel**, and it also breaks duty-cycle limits far below that level. Confirming everything doesn't scale.

---

## 5. Network Management and Adaptive Data Rate
📖 Review: [MAC commands](../LoRaWAN-Mind_Map/LoRaWAN_MAC/MAC_Commands.md) · [Data Rate & ADR](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Data_Rates_ADR.md)

### WAN-ST-29
They let the **network manage the device's radio**: data rate, power, channels, timing, status. They are a conversation between the Network Server and the device's LoRaWAN stack, and the application never sees them.

### WAN-ST-30
They are **network housekeeping**. Keeping them in the stack separates concerns: application code doesn't depend on radio management, and the network can change settings without affecting it.

### WAN-ST-31
This is **piggybacking**: using a frame that goes out anyway saves airtime and energy, which is precious on such a slow network.

### WAN-ST-32
Give each device the **fastest data rate and lowest power its link allows**. This saves battery, shortens airtime, reduces collisions and increases network capacity.

### WAN-ST-33
The device can't tell how well it is heard. The **network measures every uplink at the gateways** and knows the signal quality and losses. The device only needs to allow ADR and obey.

### WAN-ST-34
Radio conditions fluctuate, and a single good frame proves little. Averaging avoids chasing noise, and the **margin** protects the link when conditions degrade, otherwise frames would be lost.

### WAN-ST-35
Its link changes faster than the network can measure and react. The data rate chosen for yesterday's position may fail today, so such devices usually use a fixed, robust setting.

### WAN-ST-36
It explicitly **asks for an answer** with a flag in its uplinks. If nothing comes back, it assumes the link is lost and **gradually falls back** to more power and a lower data rate. Otherwise a device whose link has degraded could stay unreachable forever.

### WAN-ST-37
Surplus: 5 − (−20) − 10 = **15 dB**, so **5 steps**: from SF12 to **SF7**. Airtime falls by about 25 times; any margin left over could reduce transmit power.

### WAN-ST-38
Use **SF7** (data rate 5), **power index 1**, channels **0 to 7** enabled, and send each uplink **once**.

### WAN-ST-39
**Repetitions** fight random collisions and interference, but cost airtime and don't help a link that is too weak. **A lower data rate** helps a weak signal but lengthens every frame, making collisions more likely. So: repetitions when the link is strong but disturbed, a lower data rate when it is weak.

---

## 6. Data Rates, Channels and Power
📖 Review: [Channels & frequency plans](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Channels_Frequency_Plans.md) · [Power, SF & range](../LoRaWAN-Mind_Map/LoRaWAN_MAC/Power_Range_Tradeoff.md) · [MAC layer fields](../LoRaWAN-Mind_Map/Frame/MAC_Layer_Fields.md)

### WAN-ST-40
The number ranks **speed**: a lower SF sends bits faster. The slowest and most robust setting (SF12) is therefore data rate 0.
**Trap:** high DR means *less* range, not more.

### WAN-ST-41
Spreading traffic over frequencies **reduces collisions**, lets the network carry more, and limits the damage of interference on any single channel.

### WAN-ST-42
The frames would otherwise stay on the air far too long, with more risk of collisions, more airtime and more drift. Limiting the size **keeps the time on air acceptable**.

### WAN-ST-43
It only demodulates the channels it is set to. If they don't match the devices' channels, **frames pass unheard**, even though the radio link is excellent.

### WAN-ST-44
**Use a faster data rate** (needs a stronger link); **split the data** into two frames (more airtime, risk of partial loss); **compress or pack** the data (more firmware work). Often the last is the best first step.

### WAN-ST-45
**Device**: about half the energy per frame, and it may send more often. **Network**: half the channel occupancy, so fewer collisions for everyone. This is why a margin shouldn't be left unused.

### WAN-ST-46
Without a join it never received network B's receive-window settings, so it listens at the **wrong SF**. Fix: configure them in the firmware, let the network send them with a MAC command, or use over-the-air activation, which delivers them.

### WAN-ST-47
A gateway serves **many devices** with one transmitter, so its downlinks need more airtime than any device, and a higher power compensates for distance. A permissive sub-band gives the shared fallback the capacity it needs.

### WAN-ST-48
Uplink capacity scales with channels and gateways, since a gateway receives many frames at once. Downlink doesn't: a gateway **transmits one frame at a time**, is **deaf on all channels** meanwhile, and is **duty-cycle limited** itself.

---

## 7. Multiple Choice
📖 Review: [WAN Overview](../LoRaWAN-Mind_Map/LoRaWAN_MAC/WAN_Overview.md)

### WAN-MC-01
**Key:** A T · B F · C F · D T
- **A, D — True.** This is the essence of class A.
- **B — False.** The second window uses fixed settings.
- **C — False.** One or the other.

### WAN-MC-02
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** They stay within the LoRaWAN stack.

### WAN-MC-03
**Key:** A F · B T · C T · D F
- **A — False.** The network decides, from what the gateways measure.
- **B — True.** It has no margin to spend.
- **C — True.** Shorter frames mean fewer collisions.
- **D — False.** Their links change too quickly.

### WAN-MC-04
**Key:** A F · B T · C F · D T
- **A — False.** Gateways relay frames without any keys.
- **B — True.**
- **C — False.** It broadcasts; any gateway in range may hear it.
- **D — True.** Devices aren't tied to a gateway.
