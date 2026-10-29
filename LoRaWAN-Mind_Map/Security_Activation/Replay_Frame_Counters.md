# Replay Attacks & Frame Counters

*SEC · Book §4.5.3–4.5.5 · [p.56–58][b56] · 🎯 Core*

> **In one sentence:** An attacker who **records** an encrypted frame and **replays** it can trigger the same action without understanding it; LoRaWAN stops this with **frame counters** — the server accepts an uplink only if its counter is **strictly greater** than the last one, and tampering with the counter breaks the **MIC** — plus **DevNonce** for Join-Requests.

## The attack (Figure 55 · [p.56][b56])
1. The hacker **listens** and records frames on the LoRa network.
2. Later, the hacker **transmits** them again.
Even without understanding the (encrypted) content, the **Application Server understands it** → actions repeat (e.g. "open the gate").

## The defence: frame counters (Figure 56 · [p.56][b56])
- The device **increments** a frame counter at each new frame; the server keeps its own counter of the **last valid** frame.
- **Uplink accepted only if** device counter X **>** server counter Y (**strictly greater**).
- A replayed frame has X ≤ Y → **dropped silently**.
- A hacker who **changes the counter** field → the **MIC check fails** (the MIC covers it, NwkSKey) → dropped.

## The development problem and its 3 fixes ([p.57][b57])
Every microcontroller **restart resets the counter to 0**, while the server's keeps growing → frames rejected.
1. **Disable the check** on the server: "Resets Frame Counters" (TTN, Figure 57) / disable "Frame Counter Validation" (ChirpStack, Figure 58) — ⚠️ **security risk**.
2. **Use OTAA**: each join **resets the counters on both sides**.
3. **Store the counter in non-volatile memory** and restore it at restart — **mandatory** in the most recent specification.

## Downlink and join counters
- **Downlink (§4.5.4 · [p.57–58][b57]):** a separate counter incremented by the server; the device accepts a downlink only if the received counter is **≥** its own. Figure 59 shows FCnt (up) and NFCnt (down) increasing.
- **Join-Request (§4.5.5 · [p.58][b58]):** the **DevNonce** plays the same role; per **1.0.4**, an OTAA device must **save it in non-volatile memory**, or its Join-Requests are rejected after a reset.

## 🧪 Lab: play the hacker ([p.57][b57])
1. Send a frame with a simple payload; check it on the AS.
2. Copy its **PHY payload** from the gateway logs (unreadable — you replay it anyway).
3. **Disable** the frame-counter check on the server (open the vulnerability).
4. Program the device to send a **LoRa frame (not LoRaWAN)** containing the stolen PHY payload.
5. The payload shows up again on the AS → replay succeeded.

## ⚠️ Traps
- Uplink rule: **strictly greater**; the book's downlink rule: **equal or greater**.
- Disabling counter validation in production = **replay attacks allowed**.
- In ABP the counters are the **only** replay protection; a reset without NVM breaks it.

## 🚀 Beyond the book
- Counters are **32-bit**, but only the **16 least significant bits** travel in the frame (FCnt, 2 bytes); the NS rebuilds the high bits. The full 32-bit value enters the **MIC** and the **encryption** blocks — that is why a stale counter can never be "forged".
- When a counter would wrap around, the device must **re-join** (new keys).

## 🔗 Links
- ← [OTAA](./OTAA_Join.md) · → [ABP vs OTAA](./ABP_vs_OTAA.md) · related: [NwkSKey & MIC](./Session_Keys.md)

<!-- refs:start -->

[b56]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=56 "Book, PDF p.56"
[b57]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=57 "Book, PDF p.57"
[b58]: ../../Book-LoRa-LoRaWAN-and-Internet-of-Things.pdf#page=58 "Book, PDF p.58"

<!-- refs:end -->

<!-- nav:start -->

---
📍 **5 · Security & activation (Ch. 4)** › Attacks & counters · sheet 7/9  
⬅️ [OTAA](OTAA_Join.md) · 🗺️ [SEC Overview](SEC_Overview.md) · ➡️ [ABP vs OTAA](ABP_vs_OTAA.md)
<!-- nav:end -->
