# Subject 5 — Self-Test Answers: Security & Activation

*Questions: [SEC-SelfTest-Questions.md](SEC-SelfTest-Questions.md) · Model answers in one to three sentences, then a **Trap** where useful. The cryptographic answers were re-computed with AES-CMAC / AES on the book's own keys.*

## How to read the links

| Tag | Source |
|---|---|
| **p.N** | the book, **PDF page** N (= printed page + 1); the link opens the PDF at that page |
| **⭐** | beyond the book (current specifications and practice) |

---

## 1. Session Keys and the MIC
📖 Review: [SEC Overview](../LoRaWAN-Mind_Map/Security_Activation/SEC_Overview.md) · [NwkSKey & AppSKey](../LoRaWAN-Mind_Map/Security_Activation/Session_Keys.md)

### SEC-ST-01
**NwkSKey** (Network Session Key): **authentication** between the device and the **Network Server**. **AppSKey** (Application Session Key): **encryption** between the device and the **Application Server**. Both are **128-bit AES** keys [p.40–41][b40].

### SEC-ST-02
**No.** It checks the **MIC** with the NwkSKey — "authentication, not encryption" — and forwards the still-encrypted payload to the AS, which decrypts it with the AppSKey [p.40–41][b40].

### SEC-ST-03
The **Message Integrity Code**, **4 bytes**, computed from the **(encrypted) frame** and the **NwkSKey**. The NS recomputes it on reception: transmitted MIC = generated MIC ⇒ the frame is **authenticated** [p.44–45][b44].

### SEC-ST-04
Device: **encrypt** the user data with the AppSKey, **then** add the MIC computed with the NwkSKey. Server: **check the MIC first**; **decrypt only if authentication succeeds** [p.45][b45].

### SEC-ST-05
The **same key** encrypts on the device and decrypts on the Application Server [p.44][b44].

---

## 2. End-to-End Security
📖 Review: [End-to-end security](../LoRaWAN-Mind_Map/Security_Activation/End_to_End_Security.md)

### SEC-ST-06
The user message is **encrypted on the end-device** and **decrypted only on the user's application side** (e.g. the IoT platform) [p.43][b43].

### SEC-ST-07
**End-to-end security is not enabled**: the NS and AS run in the **same infrastructure**, so the server operator can read your data [p.43][b43].

### SEC-ST-08
(1) **Integrate your own Application Server**, holding the AppSKey (made easier once NS ↔ AS communication is normalized) [p.43–44][b43]; (2) use a **Join Server**, so that the AppSKey is never known by the NS [p.55][b55].

### SEC-ST-21
The join is handled by the JS instead of the NS → the **AppSKey is not known by the Network Server**, which therefore **cannot access user data** — "a great improvement in terms of security" [p.55][b55]. It also makes **changing network** easy.

---

## 3. ABP
📖 Review: [ABP](../LoRaWAN-Mind_Map/Security_Activation/ABP.md)

### SEC-ST-09
**DevAddr** (identification), **NwkSKey** (authentication), **AppSKey** (encryption). Provided by **ABP** or **OTAA** [p.49][b49].

### SEC-ST-10
**Static** DevAddr, NwkSKey and AppSKey are **stored in the device** and the **same values in the LoRaWAN server**; once configured, the device can send and receive **immediately** — the simplest method, for prototypes [p.49–50][b49].

### SEC-ST-11
ABP doesn't need it on air, but the **NS uses the DevEUI to identify** its registered devices [p.77][b77].

---

## 4. OTAA and the Join Procedure
📖 Review: [OTAA — the Join procedure](../LoRaWAN-Mind_Map/Security_Activation/OTAA_Join.md)

### SEC-ST-12
**DevEUI**, **AppEUI/JoinEUI**, **AppKey** — the same three values are known by the server [p.50][b50].

### SEC-ST-13
**8 bytes**, always unique. The DevEUI is like an **Ethernet MAC address** (often fixed in factory firmware) [p.51][b51].

### SEC-ST-14
It **authenticates the Join-Request**, **encrypts the Join-Accept**, and **generates the session keys** [p.51][b51].

### SEC-ST-15
Up to 1.0.3 the field identified an **application** (AppEUI); from **1.0.4** it identifies a **Join Server** (JoinEUI). Without a Join Server, use **0000000000000000** [p.51–52][b51].

### SEC-ST-16
**JoinEUI (8 B) · DevEUI (8 B) · DevNonce (2 B)** plus a **4-byte MIC** computed with the AppKey. It is **not encrypted**: DevEUI and JoinEUI are visible in gateway and NS logs [p.53][b53].

### SEC-ST-17
**JoinNonce (3) · NetID (3) · DevAddr (4) · DLSettings (1) · RXDelay (1) · CFList (16, optional)** [p.54][b54].

### SEC-ST-18
**No.** The device **computes** the same NwkSKey and AppSKey from the Join-Accept content (**JoinNonce**, NetID…) and its AppKey [p.54][b54].
**Trap:** keys never travel over the air.

### SEC-ST-19
**5 s (RX1)** or **6 s (RX2)** after the Join-Request [p.54][b54].

### SEC-ST-20
Device: **DevAddr, NwkSKey, AppSKey** · NS: **DevAddr, NwkSKey** · AS: **AppSKey** (transferred in step 5) [p.53][b53].

### SEC-ST-30
MHDR **00** = Join-Request · JoinEUI **0000000000000000** · DevEUI bytes reversed → **E24F43FFFE44BFEE** · DevNonce `3c 3a` → **0x3A3C** · MIC **06ED7AF5**. Fields travel **little-endian** [p.54][b54].

---

## 5. Replay Attacks and Frame Counters
📖 Review: [Replay attacks & frame counters](../LoRaWAN-Mind_Map/Security_Activation/Replay_Frame_Counters.md)

### SEC-ST-22
A hacker **records** encrypted frames and **transmits them again** later. They don't need to understand them: the **Application Server** understands the content, so the action is **repeated** [p.56][b56].

### SEC-ST-23
The server accepts an uplink only if its counter is **strictly greater** than the last valid one; otherwise it **drops it silently**. Changing the counter breaks the **MIC** (computed with the NwkSKey, which the hacker lacks) [p.56][b56].

### SEC-ST-24
Each microcontroller **restart resets the counter to 0** while the server's keeps growing. Fixes: (1) let the server **reset/ignore counters** (security risk); (2) use **OTAA** — each join resets both counters; (3) **save the counter in non-volatile memory** — mandatory in the latest specification [p.57][b57].

### SEC-ST-25
The **DevNonce**; per 1.0.4 an OTAA device must **save it in non-volatile memory**, or its Join-Requests are rejected after a reset [p.58][b58].

### SEC-ST-26
(1) Send a frame and check it on the AS · (2) copy its **PHY payload** from the gateway logs · (3) **disable the frame-counter check** · (4) send a **plain LoRa frame** carrying the stolen PHY payload · (5) the payload shows up again on the AS [p.57][b57].

---

## 6. ABP vs OTAA
📖 Review: [ABP vs OTAA](../LoRaWAN-Mind_Map/Security_Activation/ABP_vs_OTAA.md) · [SEC exercises](../LoRaWAN-Mind_Map/Security_Activation/Self_Test/SEC_Exercises.md)

### SEC-ST-27
The key **permanently stored** in the device: the **session keys** (ABP) or the **root key AppKey** (OTAA). They must live in **highly secured memory** [p.55][b55].

### SEC-ST-28
ABP: every **DevAddr and session key** must be copied to the new provider, and nothing guarantees the old one **erased** them — it could keep listening. OTAA: tell the **Join Server** the new NS; the **AppKey stays put** and a new join creates **new session keys** [p.55][b55].

### SEC-ST-29
**DLSettings** (RX1/RX2 data rates), **RXDelay** (RX1 delay) and **CFList** (extra channels) — only in the Join-Accept. ABP relies on **MAC commands** (or its firmware) [p.58–59][b58].

### SEC-ST-31
⭐ MIC = the **first 4 bytes of AES-CMAC**(NwkSKey, B0 | MHDR | FHDR | FPort | FRMPayload), where **B0** holds the direction, DevAddr, the **32-bit FCnt** and the message length. On the book's frame it gives **86EE5074** ✓.

### SEC-ST-32
⭐ AES-128 in **counter mode**: blocks $A_i$ (0x01 | direction | DevAddr | FCnt | i) are encrypted with the **AppSKey** and **XORed** with the payload. With **FPort = 0** (MAC commands only) the **NwkSKey** is used. `D6` → **01** on the book's frame ✓.

### SEC-ST-33
⭐ NwkSKey = AES-128(AppKey, **0x01** | JoinNonce | NetID | DevNonce | pad) · AppSKey = AES-128(AppKey, **0x02** | …). A reused DevNonce lets an attacker **replay an old join** and push the parties back to **old session keys and counters**, re-opening old traffic to replay; hence a **non-repeating, NVM-stored DevNonce**.

### SEC-ST-34
⭐ Root keys **NwkKey** and **AppKey**; session keys **FNwkSIntKey**, **SNwkSIntKey**, **NwkSEncKey** (network) and **AppSKey**; plus **JSIntKey** and **JSEncKey** for join messages.

### SEC-ST-35
⭐ Both sides keep **32-bit** counters; the NS rebuilds the high 16 bits from the last value it saw. The **full 32-bit** value enters the MIC (B0) and the encryption blocks ($A_i$), so an old frame can never be made valid again; before a counter wraps, the device must **re-join**.

---

## 7. Scenarios
📖 Review: [Replay attacks & frame counters](../LoRaWAN-Mind_Map/Security_Activation/Replay_Frame_Counters.md) · [ABP vs OTAA](../LoRaWAN-Mind_Map/Security_Activation/ABP_vs_OTAA.md) · [SEC exercises](../LoRaWAN-Mind_Map/Security_Activation/Self_Test/SEC_Exercises.md)

### SEC-ST-36
A **replay attack**: someone recorded the encrypted frame and sent it again. It got through because the server's **frame-counter check was disabled** (TTN "Resets Frame Counters", ChirpStack "Frame Counter Validation" off) — with the check on, an FCnt not **strictly greater** is dropped [p.56–57][b56].

### SEC-ST-37
The reset restarted the device's **FCnt at 0**, while the server expects a value **greater than its last one** → frames dropped silently. Production fix: **store FCnt in non-volatile memory** (mandatory in recent versions) — or use **OTAA**, where a re-join resets both counters [p.57][b57].
**Trap:** disabling the counter check "fixes" it by opening a replay hole.

### SEC-ST-38
**OTAA with a Join Server**: changing operator = pointing the JS to the new NS and re-joining, with no key copying, and session keys renewed at each join. The **AppKey** lives in **secured memory** (a secure element) in the device, and in the JS/HSM on the server side [p.55][b55].

---

## 8. Multiple Choice
📖 Review: [SEC Overview](../LoRaWAN-Mind_Map/Security_Activation/SEC_Overview.md)

### SEC-MC-01
**Key:** A F · B T · C F · D T
- **A — False.** The Join-Request is **authenticated (MIC)** but **not encrypted** [p.53][b53].
- **B — True.** [p.54][b54].
- **C — False.** Keys are **derived**, not transferred [p.54][b54].
- **D — True.** JoinEUI, DevEUI, DevNonce [p.53][b53].

### SEC-MC-02
**Key:** A T · B F · C T · D T
- **A — True.** [p.44–45][b44].
- **B — False.** Gateways and the NS cannot understand the user data [p.44][b44].
- **C — True.** [p.45][b45].
- **D — True.** [p.44][b44].

### SEC-MC-03
**Key:** A F · B T · C T · D T
- **A — False.** It must be **strictly greater** [p.56][b56].
- **B, C, D — True.** [p.57][b57].

### SEC-MC-04
**Key:** A T · B T · C T · D F
- **A, B, C — True.** Table 14 [p.59][b59].
- **D — False.** OTAA stores the **root key** permanently; session keys are **renewed** at each join [p.55][b55].

<!-- refs:start -->

[b40]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=40 "Book, PDF p.40"
[b43]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=43 "Book, PDF p.43"
[b44]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=44 "Book, PDF p.44"
[b45]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=45 "Book, PDF p.45"
[b49]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=49 "Book, PDF p.49"
[b50]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=50 "Book, PDF p.50"
[b51]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=51 "Book, PDF p.51"
[b53]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=53 "Book, PDF p.53"
[b54]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=54 "Book, PDF p.54"
[b55]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=55 "Book, PDF p.55"
[b56]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=56 "Book, PDF p.56"
[b57]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=57 "Book, PDF p.57"
[b58]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=58 "Book, PDF p.58"
[b59]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=59 "Book, PDF p.59"
[b77]: ../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=77 "Book, PDF p.77"

<!-- refs:end -->
