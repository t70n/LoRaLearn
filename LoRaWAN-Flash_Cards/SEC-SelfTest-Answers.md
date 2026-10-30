# Subject 5 — Self-Test Answers: Security & Activation

*Questions: [SEC-SelfTest-Questions.md](SEC-SelfTest-Questions.md) · Model answers explain the reasoning; a **Trap** flags a classic misconception. Each section links to the sheets to review.*

---

## 1. Authenticating and Encrypting
📖 Review: [NwkSKey & AppSKey](../LoRaWAN-Mind_Map/Security_Activation/Session_Keys.md) · [SEC Overview](../LoRaWAN-Mind_Map/Security_Activation/SEC_Overview.md)

### SEC-ST-01
**Authentication** proves who sent the message and that it wasn't changed. **Encryption** hides its content. A message can be readable but authentic, or secret but forged, so LoRaWAN does both.

### SEC-ST-02
The two jobs belong to different parties. The **network key** lets the Network Server check frames; the **application key** protects the data. With separate keys, the network operator can run the network **without reading your data**.

### SEC-ST-03
**No.** Encryption hides content but doesn't stop someone flipping bits, which would silently change the decrypted value. The **MIC** detects any change and proves the sender holds the key.

### SEC-ST-04
The Network Server can verify a frame **without decrypting it**, so it never needs the application key. Forged frames are dropped immediately, before any decryption takes place.

### SEC-ST-05
Both sides already hold the same key. The receiver **recomputes** the code from the received frame with its copy of the key and compares. An attacker without the key can't produce a matching code.

### SEC-ST-06
Long codes would waste scarce airtime. Guessing would take billions of tries for one frame, each one a radio transmission on a slow, airtime-limited channel, so brute force over the air isn't practical.

### SEC-ST-07
Both can read the **headers**: address, counter, port. Neither can read the **encrypted payload** without the application key. The gateway can't even verify the MIC.

---

## 2. End-to-End Security
📖 Review: [End-to-end security](../LoRaWAN-Mind_Map/Security_Activation/End_to_End_Security.md)

### SEC-ST-08
Data is encrypted on the device and decrypted only on the **user's side**, so no intermediary in between can read it.

### SEC-ST-09
The provider holds the application key, so there is **no end-to-end security**: it can read your data. For sensitive data, your security policy may not accept that.

### SEC-ST-10
Keep the **application key on your side**: run your own Application Server, so the operator only forwards encrypted payloads. A separate **Join Server** helps by deriving keys without giving the application key to the Network Server.

### SEC-ST-11
**Not necessarily.** If the data is decrypted in the provider's server and then re-encrypted for HTTPS, it is **in clear in between**. That is two protected segments, not end-to-end.

---

## 3. Activating a Device
📖 Review: [ABP](../LoRaWAN-Mind_Map/Security_Activation/ABP.md) · [OTAA — the Join procedure](../LoRaWAN-Mind_Map/Security_Activation/OTAA_Join.md)

### SEC-ST-12
A **device address** and the **two session keys**. Activation is how those get to both sides.

### SEC-ST-13
**ABP**: address and session keys are written in advance into the device and the server. **OTAA**: the device starts with a long-term root key and negotiates a fresh address and session keys with the network through a join exchange.

### SEC-ST-14
Both hold the same **root key**. The join exchange shares only non-secret random values, and each side **computes** the keys from them. A listener sees the values but, without the root key, can't derive the keys.

### SEC-ST-15
The Join-Request only carries identifiers and a nonce, with nothing secret, and the server must read it to find the right root key. It is **authenticated**, so nobody can fake it. The Join-Accept carries settings such as the assigned address, and is **encrypted**.

### SEC-ST-16
Otherwise an attacker could **replay an old join** and make the parties reuse old keys. Fresh values give new session keys at each join.

### SEC-ST-17
Its **radio configuration**: receive-window settings, the delay before the first window, and extra channels. Devices can thus adapt to the network automatically instead of having these values built into their firmware.

### SEC-ST-18
That identifier tells the network **which Join Server** handles the device. With no separate Join Server, there is nothing to look up, as the Network Server handles the join itself.

### SEC-ST-19
Reverse the bytes: device **E24F43FFFE44BFEE**, nonce **0x3A3C**. The Join-Request is **authenticated but not encrypted**, so anyone listening can read these fields.

### SEC-ST-20
**Device**: all three. **Network Server**: address and network key. **Application Server**: application key. Each party holds only what it needs.

---

## 4. Replay Attacks and Counters
📖 Review: [Replay attacks & frame counters](../LoRaWAN-Mind_Map/Security_Activation/Replay_Frame_Counters.md)

### SEC-ST-21
The attacker **records a valid frame and sends it again later**. There is no need to understand it: the frame is genuine, so the server would accept it and repeat the action, for example "open the gate".

### SEC-ST-22
The server accepts only a counter **greater than the last one seen**, so an old frame is rejected. Changing the counter invalidates the **MIC**, and only the key holder can compute a new one.

### SEC-ST-23
The reset restarts the device's counter at zero, below what the server has seen. Disabling the check makes frames pass again, but **re-opens the replay attack** that it was there to stop.

### SEC-ST-24
Each join creates **new session keys and resets the counters** on both sides. An old frame was protected by old keys, so it can't be replayed in the new session.

### SEC-ST-25
**42 and 45** are accepted; 41 and 40 are rejected as replays. A jump only means that some frames were lost, which is normal, and it even helps the network estimate packet loss.

### SEC-ST-26
A **replay**: someone (or something) re-sent a recorded frame. It could only pass because **counter validation was disabled** on the server.

### SEC-ST-27
Store the frame counter in **non-volatile memory**, and restore it at start-up, or better, move to **OTAA**.

---

## 5. Choosing an Activation Method
📖 Review: [ABP vs OTAA](../LoRaWAN-Mind_Map/Security_Activation/ABP_vs_OTAA.md) · [SEC exercises](../LoRaWAN-Mind_Map/Security_Activation/Self_Test/SEC_Exercises.md)

### SEC-ST-28
ABP is **simple**: no join, no downlink needed. OTAA gives **fresh session keys**, automatic radio settings, and easy network changes, so it is both safer and more flexible.

### SEC-ST-29
**ABP**: the session keys, which never change, so one theft compromises all past and future traffic of that device. **OTAA**: the root key, which should be kept in protected memory.

### SEC-ST-30
With ABP, all addresses and keys must be **copied to the new operator**, and the old operator may keep them. With OTAA, a Join Server is pointed at the new network and devices **re-join** with new keys, while the root key never moves.

### SEC-ST-31
**OTAA with a Join Server** you control, and root keys in a **secure element** on the devices and a protected store on the server side. This allows key renewal and operator changes.

### SEC-ST-32
It is the first 4 bytes of **AES-CMAC** with the network key over a block containing direction, address, 32-bit counter and length, followed by the frame. Including them means that a frame **can't be reused** in another direction or at another counter value.

### SEC-ST-33
The same inputs give the **same keystream**. XORing two ciphertexts then cancels it and gives the XOR of two plaintexts, which leaks information. This is another reason why **counters must never restart under the same keys**, as happens with careless ABP.

### SEC-ST-34
A repeated nonce would allow a **recorded join to be replayed**, pushing a party back to old keys and counters, and so re-opening old traffic. Devices must therefore keep it in **non-volatile memory**.

### SEC-ST-35
Both sides track the full value. The server **reconstructs the high bits** from the last value it saw, and the full 32 bits enter the MIC and encryption. Before the counter wraps, the device must **re-join**.

### SEC-ST-36
It **separates roles** more strictly, for example in roaming: the serving and forwarding networks can each hold only the keys they need, and MAC commands get their own encryption. A compromised party learns less.

---

## 6. Multiple Choice
📖 Review: [SEC Overview](../LoRaWAN-Mind_Map/Security_Activation/SEC_Overview.md)

### SEC-MC-01
**Key:** A F · B T · C T · D T
- **A — False.** Both sides derive them; they never travel over the air.
- **B — True.** The Join-Request isn't encrypted.
- **C — True.** It is authenticated with the root key.
- **D — True.** That is OTAA's main advantage.

### SEC-MC-02
**Key:** A T · B F · C T · D T
- **A, C, D — True.**
- **B — False.** Gateways hold no keys.

### SEC-MC-03
**Key:** A F · B T · C T · D T
- **A — False.** The counter must be strictly greater.
- **B — True.** Frames may have been lost.
- **C, D — True.**

### SEC-MC-04
**Key:** A F · B T · C T · D T
- **A — False.** ABP frames are encrypted and authenticated too.
- **B — True.** It comes in the join response.
- **C — True.** The join needs a reply.
- **D — True.** Unless someone changes them by hand.
