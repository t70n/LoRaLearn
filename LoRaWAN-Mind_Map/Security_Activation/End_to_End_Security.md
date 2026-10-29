# End-to-End Security

*SEC · Book §4.2.6, §4.4.3 note, §7.1 · [p.42–44][b42] · [p.55][b55] · [p.92–93][b92] · 🎯 Core*

> **In one sentence:** End-to-end security means the payload is **encrypted on the device** and **decrypted only on the user's side**; when an operator runs the **Network Server and the Application Server together**, it can read your data — the fix is your **own Application Server** and a **Join Server** that keeps the AppSKey away from the NS.

## Definition ([p.43][b43])
> "End-to-end security is the ability to have the user message **encrypted on the end-device** and **decrypted on the user application side** (IoT platform for example)."

## The common (weak) setup ([p.43][b43])
- NS and AS are **often used in the same infrastructure** → not the initial idea of LoRaWAN: **no end-to-end security**.
- 🚩 **Red flag:** "Any time you see your data **decrypted in your LoRaWAN server**, end-to-end security is **not** enabled" — e.g. the clear payload **01 02 03 04 05** displayed in the server (Figure 36). Your security standard may not accept that your provider can see your data.

## The fix ([p.43–44][b43])
- **Integrate your own Application Server** (not always easy).
- Once the **NS ↔ AS communication is normalized** by the LoRa Alliance, the optimized architecture becomes: Devices → Gateways → **NS (operator)** → **AS = user application** with the **AppSKey** (Figure 37). The name "Application Server" then makes full sense.
- In that case the **IoT platform is the AS** itself ([p.92–93][b92]).

## The Join Server ([p.55][b55])
In the most recent specification revisions, the **Join procedure** is handled by a separate **Join Server**, not by the NS → the **AppSKey is not known by the NS**, which therefore **cannot access user data**: "a great improvement in terms of security". It also eases **changing network** ([ABP vs OTAA](./ABP_vs_OTAA.md)).

## ⚠️ Traps
- Encryption between device and AS is **always** there; the question is **who runs the AS** (who holds the AppSKey).
- HTTPS/MQTTS between the server and the platform protect the **transport**, not end-to-end confidentiality from the operator.

## 🚀 Beyond the book
- The NS–JS–AS interfaces are now standardized by the **LoRaWAN Backend Interfaces** specification (TS002).
- Payload **decoders/formatters** running inside the network server (TTS, ChirpStack) need the clear payload — convenient, but they mean the server side sees the data.
- Keys can be held in a **Hardware Security Module (HSM)** on the server side and a **Secure Element (SE)** on the device side — both acronyms appear in the book's list.

## 🔗 Links
- ← [NwkSKey & AppSKey](./Session_Keys.md) · → [ABP](./ABP.md) · related: [Network architecture](../LoRaWAN_MAC/Network_Architecture.md)

<!-- refs:start -->

[b42]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=42 "Book, PDF p.42"
[b43]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=43 "Book, PDF p.43"
[b55]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=55 "Book, PDF p.55"
[b92]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=92 "Book, PDF p.92"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › Two session keys · sheet 4/9  
⬅️ [NwkSKey & AppSKey: authenticate, encrypt](Session_Keys.md) · 🗺️ [SEC Overview](SEC_Overview.md) · ➡️ [ABP](ABP.md)
<!-- nav:end -->
