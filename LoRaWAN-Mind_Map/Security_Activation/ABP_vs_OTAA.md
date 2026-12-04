# ABP vs OTAA

*SEC · Book §4.5 · [p.55–59][b55] · 🎯 Core*

> **In one sentence:** ABP is simpler, but it keeps the **same session keys forever**, makes **changing network** risky and gives the device **no Join-Accept settings**; OTAA renews session keys at each join from a protected **root key**, supports a **Join Server**, and receives **DLSettings, RXDelay and CFList** — so **OTAA should always be preferred**.

## Security (§4.5.1 · [p.55][b55])
- Weak point of each method = the key **permanently stored** in the device:
  - **ABP**: the **session keys** NwkSKey and AppSKey;
  - **OTAA**: the **root key** AppKey.
  → store them in **highly secured memory** (Figure 54).
- ABP keeps session keys **forever** → greater chance of theft by **brute force**, especially if the device replays the same sequences or **resets with the same behaviour** (allowed **until LoRaWAN 1.0.3**).
- Handling ABP session keys (e.g. to change operator) gives **more chances to expose** them.
- ➡️ "From a security standpoint, the **OTAA activation mode should always be preferred**."

## Network change (§4.5.2 · [p.55][b55])
- **ABP**: manually transfer **all DevAddr and session keys** to the new provider; no guarantee the old one **erased** them → it could **keep listening** = security threat.
- **OTAA**: with a **Join Server**, just tell the JS that another NS is used; the **AppKey stays in its safe place**; only **session keys are regenerated** by a new Join-Request.

## Communication parameters (§4.5.6 · [p.58–59][b58])
Only the **Join-Accept** carries **DLSettings** (SF/BW of RX1 and RX2), **RX Delay** (RX1 delay) and **CFList** (channels 3–7) → an ABP device **cannot benefit** from them (Figure 61).

## Summary (Table 14 · [p.59][b59])

| | **ABP** | **OTAA** |
|---|---|---|
| Global security | secure | **very secure** |
| Frame counter management | backup in **non-volatile memory mandatory**; possibility to **disable the counter check** (security threat) | **supported by OTAA** (reset at each join) |
| Network change | **complicated and unsecured** | supported with a **Join Server** |
| Modification of RX Delay, DLSettings | managed by **MAC commands** | **supported by OTAA** (Join-Accept) |
| Adding channels | managed by **MAC command** | **supported by OTAA** (CFList) |

## ⚠️ Traps
- "ABP = insecure" is wrong: it is **secure**, OTAA is **very secure**.
- The OTAA weak point is the **AppKey** in the device — not the session keys.
- An ABP device can still get channels/RX settings, but only through **MAC commands** (NewChannelReq, RXParamSetupReq, RXTimingSetupReq) or its firmware.

## 🚀 Beyond the book
- Device-side **secure elements** (e.g. Microchip ATECC608 "TNGLORA", Semtech LR11xx crypto engine) store the AppKey so firmware never sees it; servers use **HSMs**.
- With OTAA, a device can be **re-joined** periodically (or forced with ForceRejoinReq in 1.1) to rotate session keys.

## 🔗 Links
- ← [Replay attacks & frame counters](./Replay_Frame_Counters.md) · → next subject: [FRAME Overview](../Frame/FRAME_Overview.md)

<!-- refs:start -->

[b55]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=55 "Book, PDF p.55"
[b58]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=58 "Book, PDF p.58"
[b59]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=59 "Book, PDF p.59"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › Attacks & counters · sheet 8/9  
⬅️ [Replay attacks & frame counters](Replay_Frame_Counters.md) · 🗺️ [SEC Overview](SEC_Overview.md) · ➡️ [SEC exercises (incl. decrypting a real frame)](Self_Test/SEC_Exercises.md)
<!-- nav:end -->
