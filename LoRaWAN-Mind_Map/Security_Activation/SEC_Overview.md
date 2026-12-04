# Subject 5 — Security & Activation (Overview & Study Guide)

*Source: Book Ch. 4 — §4.2.3–4.2.9 security, §4.4 activation, §4.5 pros and cons ([p.40–45][b40], [p.49–59][b49]) · p. = PDF page*

> **One sentence:** Every LoRaWAN frame is **encrypted** with the **AppSKey** (device ↔ Application Server) and then **authenticated** by a 4-byte **MIC** computed with the **NwkSKey** (device ↔ Network Server); a device gets its **DevAddr + two session keys** either **hard-coded (ABP)** or through a **Join-Request / Join-Accept** exchange derived from a root **AppKey (OTAA)** — and **frame counters / DevNonce** stop replay attacks, which is why **OTAA is always preferred**.

## The storyline

```
 TWO SESSION KEYS (AES-128)
   NwkSKey: AUTHENTICATION device ⇄ NS  → MIC (4 bytes) — not encryption
   AppSKey: ENCRYPTION device ⇄ AS     → FRMPayload (symmetric: same key both ends)
   frame = header | AppSKey-encrypted data | MIC(NwkSKey)  → server decrypts ONLY IF the MIC is valid
 END-TO-END SECURITY = encrypted on the device, decrypted only by the user side
   NS + AS in one operator's box → the operator sees your data ("01 02 03 04 05" in clear)
   → own AS, Join Server (NS never learns AppSKey)
 ACTIVATION = give DevAddr + NwkSKey + AppSKey to both sides
   ABP: stored in device and server at once (simple, prototypes)
   OTAA: DevEUI + JoinEUI(AppEUI) + AppKey  → (1) Join-Request [JoinEUI, DevEUI, DevNonce + MIC]
         (2) NS derives keys (3) Join-Accept [JoinNonce, NetID, DevAddr, DLSettings, RXDelay, CFList] encrypted with AppKey, at 5 s / 6 s
         (4) device derives the same keys (5) AppSKey → AS
 REPLAY ATTACKS: record & resend an encrypted frame
   uplink FCnt must be STRICTLY greater · changing FCnt breaks the MIC
   resets during development → (1) disable the check (risk) (2) use OTAA (3) save FCnt in NVM (mandatory now)
   downlink counter · DevNonce for Join-Requests (NVM since 1.0.4)
 ABP vs OTAA: stored session keys vs root key · network change · DLSettings/RXDelay/CFList only via OTAA → OTAA preferred
```

## Table of contents

| Section | Sheets |
|---|---|
| **Two session keys** | [NwkSKey & AppSKey](./Session_Keys.md) · [End-to-end security](./End_to_End_Security.md) |
| **Activation** | [ABP](./ABP.md) · [OTAA — the Join procedure](./OTAA_Join.md) |
| **Attacks & counters** | [Replay attacks & frame counters](./Replay_Frame_Counters.md) · [ABP vs OTAA](./ABP_vs_OTAA.md) |
| **Practice** | [SEC exercises](./Self_Test/SEC_Exercises.md) · [🃏 flash cards](../../LoRaWAN-Flash_Cards/SEC-SelfTest-Questions.md) |

## Who holds what (LoRaWAN 1.0.x)

| Item | Size | Device | NS | AS | Purpose |
|---|---|---|---|---|---|
| **DevEUI** | 8 bytes | ✓ | ✓ | | unique device identifier (like a MAC address) |
| **JoinEUI / AppEUI** | 8 bytes | ✓ | ✓ | | Join Server (≥ 1.0.4) / application (≤ 1.0.3) identifier; zeros if no JS |
| **AppKey** (root) | 16 bytes | ✓ | ✓ (or JS) | | authenticates Join-Request, encrypts Join-Accept, derives session keys |
| **DevAddr** | 4 bytes | ✓ | ✓ | | 32-bit address inside the network |
| **NwkSKey** | 16 bytes | ✓ | ✓ | | MIC → authentication / integrity |
| **AppSKey** | 16 bytes | ✓ | ✗ (ideally) | ✓ | payload encryption |

## Take-home messages
1. **Authentication ≠ encryption**: NwkSKey + MIC prove origin and integrity; AppSKey hides the content ([p.40–45][b40]).
2. Order: **encrypt first, then MIC** over the encrypted frame; **decrypt only after** a valid MIC ([p.45][b45]).
3. Seeing your **clear payload in the LoRaWAN server** means **no end-to-end security** ([p.43][b43]).
4. **ABP** = keys fixed forever; **OTAA** = fresh session keys at every join, from a root key that never leaves its safe place ([p.49–55][b49]).
5. The **Join-Request is not encrypted** (DevEUI/JoinEUI visible); the **Join-Accept is** (AppKey); **keys are never sent** over the air ([p.53–54][b53]).
6. **Frame counters** make replays useless: a replayed frame has an old counter; a modified counter breaks the MIC ([p.56][b56]).
7. **From a security standpoint, OTAA should always be preferred** ([p.55][b55]).

## ⚠️ Traps
- The NS **authenticates** with the NwkSKey — it does **not decrypt** user data.
- **Session keys are not transmitted** in the Join-Accept: both sides **derive** them (JoinNonce, NetID, DevNonce + AppKey).
- In ABP the weak point is the **session keys** stored in the device; in OTAA it is the **AppKey** → both need **secure memory**.
- Disabling the frame-counter check "to fix resets" **opens the replay vulnerability**.
- **JoinEUI = AppEUI** renamed (1.0.4); "0000000000000000" is acceptable **only when no Join Server is used**.

## 🚀 For advanced users
- MIC = first 4 bytes of **AES-CMAC**(NwkSKey, B0 \| message); payload cipher = **AES-128 in counter mode** (blocks built from DevAddr, FCnt, direction). Both verified on the book's frame in the [exercises](./Self_Test/SEC_Exercises.md).
- 1.0.x key derivation: NwkSKey = AES(AppKey, 0x01 \| JoinNonce \| NetID \| DevNonce \| pad), AppSKey = AES(AppKey, 0x02 \| …).
- **LoRaWAN 1.1**: two root keys (**NwkKey**, **AppKey**), three network session keys (**FNwkSIntKey, SNwkSIntKey, NwkSEncKey**) + AppSKey, separate downlink counters (NFCntDown/AFCntDown), Rejoin-Requests, and MAC commands encrypted in FOpts.

## 🔗 Neighbours
← [WAN Overview](../LoRaWAN_MAC/WAN_Overview.md) · → [FRAME Overview](../Frame/FRAME_Overview.md)

<!-- refs:start -->

[b40]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=40 "Book, PDF p.40"
[b43]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=43 "Book, PDF p.43"
[b45]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=45 "Book, PDF p.45"
[b49]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=49 "Book, PDF p.49"
[b53]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=53 "Book, PDF p.53"
[b55]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=55 "Book, PDF p.55"
[b56]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=56 "Book, PDF p.56"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › 📖 Study guide · sheet 1/9  
⬅️ [WAN exercises](../LoRaWAN_MAC/Self_Test/WAN_Exercises.md) · 🗺️ [Mind map](../LoRaWAN_MarkMap.md) · ➡️ [SEC Glossary](SEC_Glossary.md)
<!-- nav:end -->
