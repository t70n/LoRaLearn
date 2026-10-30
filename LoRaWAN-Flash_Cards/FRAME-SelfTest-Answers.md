# Subject 6 — Self-Test Answers: The LoRa / LoRaWAN Frame

*Questions: [FRAME-SelfTest-Questions.md](FRAME-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. Layers
📖 Review: [Protocol layers](../LoRaWAN-Mind_Map/Frame/Protocol_Layers.md) · [FRAME Overview](../LoRaWAN-Mind_Map/Frame/FRAME_Overview.md)

### FRAME-ST-01
Each layer solves one problem. **Physical**: get bits across the air. **MAC**: identify, secure, acknowledge and manage. **Application**: carry the user's data. Each can evolve without changing the others.

### FRAME-ST-02
The **gateway** handles the physical layer and forwards the rest untouched. The **Network Server** works at the MAC layer. The **Application Server** handles the application payload.

### FRAME-ST-03
Airtime is the scarce resource and bit rates are tiny. With 13 bytes of overhead, a 1-byte reading pays **14 times** its size in airtime, energy and collision risk. So every field has to earn its place.

### FRAME-ST-04
1 + 4 + 1 + 2 + 3 + 1 + 10 + 4 = **26 bytes**: the usual 13 bytes of overhead, 3 of commands, and 10 of data.

---

## 2. Application Payload
📖 Review: [Application layer & FUOTA](../LoRaWAN-Mind_Map/Frame/Application_Layer.md) · [MAC layer fields](../LoRaWAN-Mind_Map/Frame/MAC_Layer_Fields.md)

### FRAME-ST-05
You are free to pack data as tightly as you like, but the receiving side must know how to **decode** it. Usually a small decoder on the server turns the bytes into readable values.

### FRAME-ST-06
JSON costs 13 bytes for the same information. Every byte means **airtime, energy, and collision risk**, and payloads are limited. A compact binary format is decoded on the server, where resources are plentiful.

### FRAME-ST-07
Temperature: (value + 40) × 10 gives 0 to 1,250, which fits in **2 bytes** (even 11 bits). Battery: **1 byte**. So **3 bytes** in total, with the scaling documented for the decoder.

### FRAME-ST-08
A firmware image is huge compared with the bit rate, and downlink is scarce. **Multicast** sends one transmission to many devices, and **fragmentation with redundancy** lets each device rebuild the image despite losses.

### FRAME-ST-09
It tells the receiver **what kind of data this is** without using payload bytes, for example status on one port and measurements on another. It also separates standard services from application traffic.

---

## 3. MAC Layer
📖 Review: [MAC layer fields](../LoRaWAN-Mind_Map/Frame/MAC_Layer_Fields.md)

### FRAME-ST-10
**What kind of frame is it?** (message type). **Who is it from?** (device address). **What control flags apply?** (ADR, ACK). **Which frame is it?** (counter). **Is it genuine?** (integrity code).

### FRAME-ST-11
Small commands can **piggyback** on a data frame cheaply. The field is limited to 15 bytes because the length must fit in 4 bits and the headers must stay small, so larger exchanges need a frame of their own.

### FRAME-ST-12
The **MAC payload** also holds the frame header and the port; the application payload is just the user data. With no MAC commands, the MAC payload is **8 bytes** larger.

### FRAME-ST-13
**No.** MAC commands use the same room: 48 + 5 = 53 bytes against 51 available. The MAC answer must go in another frame, or the data must be reduced.

---

## 4. Physical Layer
📖 Review: [PHY layer](../LoRaWAN-Mind_Map/Frame/PHY_Layer.md)

### FRAME-ST-14
There is **no synchronization** to maintain between devices and gateways, and no scheduling. A preamble to catch the frame, a short header and a checksum are all that is needed.

### FRAME-ST-15
The **CRC** detects **accidental radio errors**, and anyone can compute it. The **MIC** detects **deliberate tampering**, and needs a secret key. The first catches noise, the second catches attackers.

### FRAME-ST-16
The header tells the receiver how to decode everything that follows. If it is lost, the **whole frame is lost**, so it gets the most protection.

### FRAME-ST-17
Downlink airtime is scarce and the MIC already checks integrity, so the CRC can go. **Inverted chirps** mean that devices don't hear other devices, and gateways don't hear other gateways: everyone listens only to the other direction.

---

## 5. Reading Frames by Hand
📖 Review: [JSON & Base64](../LoRaWAN-Mind_Map/Frame/JSON_Base64.md) · [Decoding an uplink](../LoRaWAN-Mind_Map/Frame/Decoding_Walkthrough.md) · [FRAME exercises](../LoRaWAN-Mind_Map/Frame/Self_Test/FRAME_Exercises.md)

### FRAME-ST-18
The data travels in **JSON**, which is text, and raw bytes may be unprintable. Hex is safe but doubles the size. **Base64** stays printable and adds only about a third.

### FRAME-ST-19
The Network Server needs them to **choose the gateway for a downlink** and to run **ADR**. They are also precious for diagnosing a link.

### FRAME-ST-20
Bits: `010010 000110 1001`+`00` → 18, 6, 36 → **S G k** → three characters, so one "=" → **"SGk="**.

### FRAME-ST-21
**Zero bits** complete a partial 6-bit group, so they are part of a real character. **"="** stands for a whole missing character and keeps the length a multiple of 4.

### FRAME-ST-22
Type **40** · address **D3 1A 01 26** · control **00** · counter **07 00** · port **0F** · payload **D6** · MIC **86 EE 50 74**.

### FRAME-ST-23
Address **0x26011AD3**, counter **7**, port **15**.
**Trap:** reading the address in the on-air order gives the wrong device.

### FRAME-ST-24
The address, counter, port and flags are **in clear**, so traffic patterns are visible. The single byte `D6` is **encrypted**; only the holder of the application key gets the real value.

### FRAME-ST-25
0x40 = 010… **unconfirmed uplink**; 0x80 = 100… **confirmed uplink**; 0x60 = 011… **unconfirmed downlink**; 0x20 = 001… **Join-Accept**.

### FRAME-ST-26
0xA0 = 1010 0000: **ADR on, ACK set**, no commands. 0x83 = 1000 0011: **ADR on**, **3 bytes** of MAC commands in the header.

### FRAME-ST-27
ADR request: data rate **5**, power index **1**, channel mask **0x00FF** (channels 0–7), **1** transmission per frame.

### FRAME-ST-28
**Port 0** means the payload holds only MAC commands, so the network can send longer management messages. High ports are reserved for test and standard services. This way, application ports can never clash with them.

---

## 6. Multiple Choice
📖 Review: [FRAME Overview](../LoRaWAN-Mind_Map/Frame/FRAME_Overview.md)

### FRAME-MC-01
**Key:** A T · B T · C F · D T
- **A — True.** Only the payload is encrypted.
- **B — True.** Otherwise a counter could be changed.
- **C — False.** The field is often empty.
- **D — True.** For example, an empty acknowledgment.

### FRAME-MC-02
**Key:** A T · B T · C F · D T
- **A, B, D — True.**
- **C — False.** It is about a third **larger** than raw bytes, but smaller than hexadecimal.

### FRAME-MC-03
**Key:** A F · B T · C T · D F
- **A — False.** 0x40 is an **unconfirmed** uplink.
- **B, C — True.**
- **D — False.** The application key is needed.
