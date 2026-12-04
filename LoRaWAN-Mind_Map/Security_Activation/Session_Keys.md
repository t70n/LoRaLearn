# NwkSKey & AppSKey: Authenticate, Encrypt

*SEC · Book §4.2.3–4.2.9 · [p.40–45][b40] · 🎯 Core*

> **In one sentence:** LoRaWAN uses **two AES-128 session keys**: the **AppSKey** encrypts the user data between the device and the **Application Server**, and the **NwkSKey** lets the **Network Server** check a 4-byte **MIC** that proves the frame is **authentic and unmodified** — encryption first, MIC second, decryption only if the MIC is valid.

## Two keys, two servers, two jobs

| | **NwkSKey** — Network Session Key | **AppSKey** — Application Session Key |
|---|---|---|
| Shared by | device ⇄ **Network Server** | device ⇄ **Application Server** |
| Purpose | **authentication** (integrity) — *not* encryption | **encryption** (confidentiality) |
| Mechanism | **MIC** field added to the frame | symmetric AES-128 encryption of the user data |
| Book | [p.40–41][b40], [p.44–45][b44] | [p.41][b41], [p.44][b44] |

## Encryption ([§4.2.7 p.44][b44])
- User data is **encrypted on the device** with the AppSKey and **decrypted on the AS** with the **same** key (symmetric).
- The gateway and the NS **cannot understand** the user data: the channel is **confidential**.

## Authentication with the MIC ([§4.2.8 p.44–45][b44])
- The MIC (**Message Integrity Code**) depends on the **encrypted** data and the **NwkSKey**.
- The NS performs the **same computation**: MIC transmitted **=** MIC generated ⇒ **authenticated**.
- Fails ⇒ the NS **drops** the frame; succeeds ⇒ forwards it to the AS ([p.41][b41]).

## Both together (Figure 40 · [p.45][b45])
```
 user data ──AppSKey──► | Header | user data encrypted | MIC |
                         └──────── NwkSKey ─────────────┘
```
**Encryption, then authentication.** On the server side, **decryption applies only if authentication succeeds**.

## ⚠️ Traps
- The NS's role is **authentication**, the AS's is **decryption** — don't swap them.
- The MIC is computed over the **encrypted** payload (plus header), not the clear one.
- A MIC protects **integrity**: change any bit (e.g. the frame counter) and the MIC check fails ([Replay attacks](./Replay_Frame_Counters.md)).

## 🚀 Beyond the book
- **MIC** = first 4 bytes of **AES-CMAC**(NwkSKey, B0 \| MHDR \| FHDR \| FPort \| FRMPayload), where B0 contains the direction, DevAddr, the 32-bit FCnt and the message length.
- **Payload encryption** = AES-128 in **counter mode**: blocks $A_i$ = (0x01, direction, DevAddr, FCnt, i) are AES-encrypted with the AppSKey and XORed with the payload. When **FPort = 0** (MAC commands only), the **NwkSKey** encrypts the payload.
- Both computations reproduce the book's frame exactly: MIC **86EE5074** and plaintext **01** → [SEC exercises](./Self_Test/SEC_Exercises.md).
- **LoRaWAN 1.1** splits the NwkSKey into **FNwkSIntKey** (forwarding NS integrity), **SNwkSIntKey** (serving NS integrity) and **NwkSEncKey** (encrypts MAC commands); root keys **NwkKey** + **AppKey**.

## 🔗 Links
- → [End-to-end security](./End_to_End_Security.md) · [MAC layer fields](../Frame/MAC_Layer_Fields.md) · [Decoding walkthrough](../Frame/Decoding_Walkthrough.md)

<!-- refs:start -->

[b40]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=40 "Book, PDF p.40"
[b41]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=41 "Book, PDF p.41"
[b44]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=44 "Book, PDF p.44"
[b45]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=45 "Book, PDF p.45"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › Two session keys · sheet 3/9  
⬅️ [SEC Glossary](SEC_Glossary.md) · 🗺️ [SEC Overview](SEC_Overview.md) · ➡️ [End-to-end security](End_to_End_Security.md)
<!-- nav:end -->
